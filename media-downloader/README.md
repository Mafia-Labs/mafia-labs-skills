# Media Downloader

Descarga los medios de una publicación como archivos individuales y genera un `metadata.json` con su orden, autor, texto, fecha cuando esté disponible y el resultado de la verificación.

| Fuente | Ruta |
| --- | --- |
| Instagram | Publicaciones, reels y carruseles de fotos y vídeos con gallery-dl. Si exige sesión, continúa desde el navegador. |
| X / Twitter | Fotos y vídeos adjuntos al post con gallery-dl. La publicación citada y la vista previa de enlaces quedan fuera. |
| YouTube | Vídeos individuales y Shorts con yt-dlp. Un enlace a un vídeo dentro de una lista descarga ese vídeo. |
| LinkedIn | yt-dlp intenta recuperar el vídeo de un post. Comprueba los adjuntos y su orden en la interfaz para verificar el post completo o importar sus fotos. |
| TikTok y Vimeo | Intenta recuperar vídeos públicos individuales con yt-dlp. Abre los enlaces cortos de TikTok para obtener el enlace al vídeo. |
| Otras webs | Importa fotos y vídeos obtenidos desde la publicación en el navegador. La disponibilidad depende del sitio. |

## Instalación

Copia la carpeta completa en `~/.agents/skills/media-downloader/`. Usa Python 3.11 o posterior en macOS o Linux, y FFmpeg con FFprobe. Instala gallery-dl y yt-dlp según las redes que uses. Para YouTube, prepara un entorno JavaScript compatible y los componentes EJS que requiera tu distribución de yt-dlp. [Guía oficial de EJS](https://github.com/yt-dlp/yt-dlp/wiki/EJS)

```bash
brew install ffmpeg gallery-dl yt-dlp deno
```

## Uso

```bash
python3 ~/.agents/skills/media-downloader/scripts/download.py 'URL'
python3 ~/.agents/skills/media-downloader/scripts/download.py 'URL' --output ./fuentes --mac
python3 ~/.agents/skills/media-downloader/scripts/download.py 'URL' --identify
```

La ruta por defecto es `~/Downloads/PLATAFORMA/ID/`. `--slide N` selecciona una pieza y usa una subcarpeta por defecto. `--expected-count N` registra un recuento comprobado en la publicación. El script transmite esa cantidad a la validación, por lo que no debe estimarse.

Las imágenes conservan el archivo servido. El vídeo y el audio se descargan juntos o se unen por copia de pistas. Con `--mac` se entrega MP4 H.264 de 8 bits y audio AAC cuando hay audio, con `faststart`. Si se requiere procesado, el original se conserva en `.originales/`. FFmpeg debe poder decodificar los medios antes de que se entreguen.

Los resultados completos se reutilizan si coincide su hash. Un resultado incompleto de gallery-dl conserva los archivos válidos para poder reintentar. El código de salida es 0 para completo, 2 para bloqueado, incompleto o sin recuento verificado y 1 para errores locales.

## Descarga desde el navegador

1. Abre la publicación en la sesión ya iniciada. Registra el texto, autor y fecha cuando estén visibles. Para un carrusel, verifica todas las posiciones con los controles de la publicación y confirma dónde termina. Usa `--identify` para obtener el campo `code` que va en el manifiesto.
2. Guarda los archivos de las piezas activas y sus variantes de mayor resolución visibles. Si tu navegador conectado ofrece `pageAssets`, identifica la imagen por su `currentSrc` y usa `bundle` con su ID. Si el inventario omite la imagen y el navegador permite descargar el elemento visible, guarda el archivo directamente desde ese elemento. Comprueba cuál de las piezas precargadas está activa y descarta avatares, miniaturas y vistas previas.
3. En vídeo, deja que se cargue el clip. Si usa un reproductor `blob:` con DASH, identifica las pistas de la misma pieza usando duración, dimensiones y peticiones observadas. Si el navegador no exporta las pistas, usa únicamente los archivos ya servidos por la CDN oficial del sitio, con una petición directa sin sesión. Si son peticiones por intervalo con `bytestart` y `byteend`, puedes solicitar el recurso sin esos parámetros para intentar obtener el archivo completo. Conserva las URLs temporales fuera de los archivos entregados. Ante una denegación, un límite o pistas ambiguas, conserva el resultado parcial.
4. Escribe un manifiesto temporal con las rutas locales. Usa `expected_count` solo cuando esté verificado. Si el vídeo tiene pistas separadas, aporta `audio_path` para unirlas por copia. Con `duration` y `source_audio_expected` puedes validar que se ha recuperado toda la duración y que la pista de audio está presente.

```json
{
  "shortcode": "IDENTIFICADOR_DE_IDENTIFY",
  "expected_count": 2,
  "author": "cuenta.ejemplo",
  "published_at": "2026-01-15T12:00:00Z",
  "caption": "Texto de la publicación",
  "items": [
    {"index": 1, "kind": "image", "path": "/ruta/local/portada.jpg"},
    {"index": 2, "kind": "video", "path": "/ruta/local/video.mp4",
     "audio_path": "/ruta/local/audio.m4a", "duration": 20.78, "source_audio_expected": true}
  ]
}
```

```bash
python3 ~/.agents/skills/media-downloader/scripts/download.py 'URL' --browser-bundle /ruta/local/manifiesto.json
```

Si el sitio ofrece un adjunto original fuera de los formatos de la skill, como un PDF de LinkedIn, guarda ese adjunto desde su opción de descarga cuando proceda e informa de él por separado. Las páginas con restricciones de acceso, los directos en curso y las colecciones de varias publicaciones requieren otro flujo.

## Motores

- [gallery-dl y sus sitios admitidos](https://github.com/mikf/gallery-dl/blob/master/docs/supportedsites.md)
- [yt-dlp y sus sitios admitidos](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)
