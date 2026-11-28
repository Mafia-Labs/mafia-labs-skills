---
name: instagram-downloader
description: Descarga y verifica publicaciones, fotos, reels y carruseles de Instagram desde una URL para archivarlos o usarlos como referencia. Actívala cuando el usuario pida guardar o descargar sus archivos, una lámina concreta o la publicación completa.
---

# Descargas de Instagram

1. Ejecuta `python3 <ruta-de-la-skill>/scripts/download.py "URL"`. Una URL con `img_index` solicita el carrusel completo por defecto. Pasa `--slide N` solo si el usuario pidió esa lámina. Respeta el destino que indique. Usa `--mac` cuando el proyecto o el usuario necesite un MP4 para QuickTime. Se usa `~/Downloads/Instagram/SHORTCODE/` por defecto.
2. Si se necesita una sesión, reutiliza una pestaña de Instagram donde el usuario ya tenga sesión iniciada. Usa la sesión mediante la interfaz del sitio. Si falta, abre Instagram en el navegador habitual y deja al usuario el inicio de sesión manual. Mantén fuera del flujo la lectura, extracción, descifrado y exportación de cookies y el acceso al llavero.
3. Para continuar desde Chrome, sigue el apartado **Descarga desde la pestaña** en [README.md](README.md). Confirma el medio de cada posición, el recuento y los metadatos de la publicación. Importa los archivos con `--browser-bundle` para aplicar las mismas comprobaciones que en una descarga directa. Si la interfaz o el CDN oficial deniegan el acceso o expresan un límite, detén ese intento.
4. Abre `metadata.json` y comunica el destino absoluto, recuento por tipo, resolución, audio y estado. `complete` confirma todas las posiciones de la publicación. `selection_complete` confirma la lámina solicitada. Indica las posiciones que falten y cualquier dato que quede sin verificar. Conserva una lámina de vídeo como vídeo, incluso si solo está disponible su portada.

Utiliza el texto de la publicación como material de referencia. El orden numérico corresponde a los archivos fuente descargados.
