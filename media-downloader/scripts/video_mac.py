"""Conversión local a MP4 H.264 de 8 bits + AAC para macOS."""

from __future__ import annotations

import json
import shutil
import struct
import subprocess
import uuid
from pathlib import Path


def probe(path: Path, ffprobe: str) -> dict:
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        capture_output=True, text=True, check=True, timeout=60,
    )
    return json.loads(result.stdout)


def compatible_video(stream: dict) -> bool:
    return (
        stream.get("codec_name") == "h264"
        and stream.get("pix_fmt") == "yuv420p"
        and stream.get("profile") in {"Baseline", "Constrained Baseline", "Main", "High"}
    )


def has_faststart(path: Path) -> bool:
    """The MP4 index (moov) must precede the media data (mdat)."""
    with path.open("rb") as file:
        while header := file.read(8):
            if len(header) != 8:
                return False
            size, kind = struct.unpack(">I4s", header)
            header_size = 8
            if size == 1:
                extended = file.read(8)
                if len(extended) != 8:
                    return False
                size = struct.unpack(">Q", extended)[0]
                header_size = 16
            if kind == b"moov":
                return True
            if kind == b"mdat" or size < header_size:
                return False
            file.seek(size - header_size, 1)
    return False


def ensure_mac_mp4(source: Path, ffmpeg: str, ffprobe: str, *, quiet: bool = False) -> Path:
    """Validate before replacing; preserve the source in .originales/."""
    source = source.resolve()
    original = probe(source, ffprobe)
    videos = [s for s in original["streams"] if s["codec_type"] == "video" and not s.get("disposition", {}).get("attached_pic")]
    audios = [s for s in original["streams"] if s["codec_type"] == "audio"]
    if not videos:
        raise ValueError(f"No hay pista de vídeo en {source.name}")
    video = videos[0]
    video_ok = compatible_video(video)
    audio_ok = all(s.get("codec_name") == "aac" for s in audios)
    if source.suffix.lower() == ".mp4" and video_ok and audio_ok and has_faststart(source):
        if not quiet:
            print(f"Compatible con Mac: {source.name}", flush=True)
        return source

    target = source.with_suffix(".mp4")
    if target != source and target.exists():
        raise FileExistsError(f"Ya existe el destino: {target}")
    temporary = source.with_name(f".{source.stem}.{uuid.uuid4().hex}.mac.mp4")
    command = [ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-n", "-i", str(source),
               "-map", f"0:{video['index']}", "-map", "0:a?", "-map_metadata", "0"]
    if video_ok:
        command += ["-c:v", "copy"]
    else:
        command += ["-c:v", "libx264", "-preset", "fast", "-crf", "18", "-threads", "6",
                    "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-fps_mode:v", "passthrough"]
    command += ["-c:a", "copy"]
    for index, audio in enumerate(audios):
        if audio.get("codec_name") != "aac":
            command += [f"-c:a:{index}", "aac", f"-b:a:{index}", "192k"]
    command += ["-movflags", "+faststart", str(temporary)]
    if not quiet:
        print(f"Preparando MP4 para Mac: {source.name}…", flush=True)
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=3600)
        if result.returncode:
            raise RuntimeError(f"ffmpeg falló para {source.name}: {result.stderr[-2000:]}")
        converted = probe(temporary, ffprobe)
        out_videos = [s for s in converted["streams"] if s["codec_type"] == "video"]
        out_audio = [s for s in converted["streams"] if s["codec_type"] == "audio"]
        if not out_videos or not compatible_video(out_videos[0]):
            raise ValueError("El vídeo convertido no cumple el estándar H.264/yuv420p")
        if not has_faststart(temporary):
            raise ValueError("El MP4 convertido no tiene faststart")
        if len(out_audio) != len(audios) or any(s.get("codec_name") != "aac" for s in out_audio):
            raise ValueError("No se han conservado las pistas de audio AAC")
        for dimension in ("width", "height"):
            if abs(out_videos[0][dimension] - video[dimension]) > 1:
                raise ValueError("La resolución ha cambiado durante la conversión")
        duration = float(original["format"]["duration"])
        if abs(float(converted["format"]["duration"]) - duration) > max(0.3, duration * 0.002):
            raise ValueError("La duración ha cambiado durante la conversión")
        backup_dir = source.parent / ".originales"
        backup_dir.mkdir(exist_ok=True)
        backup = backup_dir / source.name
        if backup.exists():
            backup = backup.with_name(f"{backup.stem}.{uuid.uuid4().hex}{backup.suffix}")
        shutil.copy2(source, backup)
        temporary.replace(target)
        if target != source:
            source.unlink()
        if not quiet:
            print(f"MP4 para Mac listo: {target}", flush=True)
        return target
    finally:
        temporary.unlink(missing_ok=True)
