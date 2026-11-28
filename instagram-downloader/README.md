# Descargas de Instagram

Skill local de Codex. Conserva imágenes y clips como archivos individuales en el orden de la publicación. Genera `metadata.json` con el autor, el texto, la fecha, la URL de entrada, la URL canónica, el estado, las posiciones y las propiedades comprobadas de los archivos.

## Instalación

Coloca esta carpeta en `~/.agents/skills/instagram-downloader/`. En macOS o Linux, usa Python 3.11 o superior, gallery-dl y FFmpeg, que incluye FFprobe. yt-dlp es opcional. En macOS puedes instalarlos o actualizarlos mediante Homebrew.

```bash
brew install gallery-dl ffmpeg yt-dlp
brew upgrade gallery-dl yt-dlp
```

Gallery-dl usa la mejor representación disponible para él, incluida DASH cuando puede importar yt-dlp. El script detecta ambos paquetes de Homebrew cuando comparten la versión de Python. Acepta fotos originales tal como las sirvió Instagram. FFprobe mide los medios y FFmpeg decodifica sus pistas. `--mac` genera MP4 más compatibles con QuickTime y conserva en `.originales/` los vídeos que requieren procesado. Por defecto se conserva el vídeo descargado y las pistas separadas se unen por copia de flujo.

## Uso

Sustituye la URL de ejemplo por la publicación que quieras descargar.

```bash
python3 ~/.agents/skills/instagram-downloader/scripts/download.py 'https://www.instagram.com/p/AbCdEfGhI_1/?img_index=1'
python3 ~/.agents/skills/instagram-downloader/scripts/download.py 'https://www.instagram.com/p/AbCdEfGhI_1/' --slide 4 --mac
```

Usa `--output RUTA` para fijar la carpeta exacta y `--expected-count N` cuando hayas comprobado el recuento en la interfaz u otra fuente independiente. Las selecciones tienen una subcarpeta predeterminada propia. Al repetir una ejecución, se comprueban las sumas de los resultados completos. Una ejecución incompleta con gallery-dl conserva los medios ya recuperados para poder reanudarla. El código de salida es 0 para un resultado completo, 2 para un resultado bloqueado, parcial o sin recuento comprobado y 1 para un error local de uso o configuración.

## Descarga desde la pestaña

1. Abre la publicación en la sesión existente del navegador. Lee autor, texto y fecha del post. Para un carrusel, navega con los controles de la publicación y confirma la posición activa y dónde termina. En una publicación con un solo archivo, verifica que la interfaz muestra una única pieza.
2. Exporta únicamente los medios de la publicación con las capacidades del navegador conectado. Si está disponible `pageAssets`, selecciona la imagen asociada al elemento activo por `currentSrc` y usa `bundle` con su ID. Si el inventario no incluye la imagen y el navegador permite descargar el elemento visible, guarda el recurso directamente desde ese elemento. Comprueba la posición tras la transición, en especial si el DOM precarga láminas contiguas. Si hay varias versiones del mismo archivo disponibles en la interfaz, elige la mayor.
3. Para vídeo, usa el archivo reproducible de la publicación. Un reproductor `blob:` puede usar DASH. Deja que se cargue el clip y vincula las pistas mostradas en la pestaña a la misma posición mediante la reproducción, la duración, las peticiones observadas y el identificador del medio cuando aparezca. Si el navegador no exporta esas pistas, puedes descargar los archivos que ya sirvió el CDN oficial con una petición directa sin sesión. Si el reproductor solicitó un intervalo con `bytestart` y `byteend`, utiliza la misma URL sin esos dos parámetros para solicitar el archivo entero. Conserva el resto de la URL tal como el navegador la observó y mantén las URLs temporales fuera de los archivos finales. Ante una denegación, un límite o versiones ambiguas, detén ese intento y conserva el resultado parcial. Las imágenes de portada no sustituyen a un clip.
4. Escribe en una carpeta temporal un manifiesto de medios locales con el formato de abajo. Conserva `duration` si la interfaz la muestra y marca `source_audio_expected` cuando puedas confirmarlo. Si tienes pistas separadas, añade `audio_path` y el script las unirá por copia. La lista debe incluir solo posiciones observadas, sin inventar las ausentes.

```json
{
  "shortcode": "AbCdEfGhI_1",
  "expected_count": 10,
  "author": "cuenta.ejemplo",
  "published_at": "2026-01-15T12:00:00Z",
  "caption": "Texto de la publicación",
  "items": [
    {"index": 1, "kind": "image", "path": "/ruta/local/portada.jpg"},
    {"index": 4, "kind": "video", "path": "/ruta/local/video.mp4",
     "audio_path": "/ruta/local/audio.m4a", "duration": 35.6}
  ]
}
```

```bash
python3 ~/.agents/skills/instagram-downloader/scripts/download.py 'https://www.instagram.com/p/AbCdEfGhI_1/' --browser-bundle /ruta/local/manifiesto.json
```

Si el navegador pide iniciar sesión, usa su flujo normal. Los descargadores de terminal solo se usan sin sesión. Si falla el extractor de un reel accesible sin sesión, el script puede probar yt-dlp. Instaloader es un respaldo manual para publicaciones públicas accesibles cuando el problema sea del extractor. Comprueba la secuencia y pasa sus archivos al mismo importador. Instálalo solo si hace falta. La ruta desde la pestaña ya cubre el caso habitual de HTTP 401.

## Referencias revisadas

- La skill de SERPDownloaders documenta el uso del medio visible en la pestaña. El flujo local aprovecha ese patrón con las capacidades del navegador que ya usa Codex. [SERPDownloaders en skills.sh](https://www.skills.sh/serpdownloaders/skills/instagram-downloader)
- La skill de yt-dlp se centra en vídeo. La skill de PM Claude Skills descarga fotos y portadas. [yt-dlp en skills.sh](https://www.skills.sh/lwmxiaobei/yt-dlp-skill/yt-dlp), [Instagram Post Downloader](https://github.com/mohitagw15856/pm-claude-skills/blob/main/skills/instagram-post-downloader/SKILL.md)
- El código y la documentación de los motores describen el alcance de cada extractor. [gallery-dl](https://github.com/mikf/gallery-dl), [yt-dlp sobre carruseles](https://github.com/yt-dlp/yt-dlp/issues/11792), [Instaloader](https://github.com/instaloader/instaloader)
