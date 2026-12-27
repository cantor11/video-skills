---
name: remotion-multimedia
description: "Leer dimensiones y duración de audio o vídeo con Mediabunny antes de montar."
---

# Medir la fuente

Con Mediabunny instalado y una URL de medios autorizada, separa la duración del contenedor de la presencia de vídeo.

```ts
import {ALL_FORMATS, Input, UrlSource} from 'mediabunny';

async function medir(url: string) {
  const input = new Input({formats: ALL_FORMATS, source: new UrlSource(url)});
  try {
    const video = await input.getPrimaryVideoTrack();
    const seconds = await input.computeDuration();
    return {seconds, width: video?.displayWidth, height: video?.displayHeight};
  } finally {
    input.dispose();
  }
}
```

Llama a la función al preparar datos o metadatos de la composición. Reutiliza el resultado entre fotogramas. Una pista de voz puede carecer de dimensiones. Para cubrir un clip completo usa `Math.ceil(seconds * fps)` tras comprobar que la duración es finita y positiva. Contrasta con ffprobe si hay rotación, múltiples pistas o diferencias de duración.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-multimedia --install
python scripts/setup.py originals --skill remotion-multimedia --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-multimedia). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
