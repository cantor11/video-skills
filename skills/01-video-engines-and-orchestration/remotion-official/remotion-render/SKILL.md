---
name: remotion-render
description: "Exportar una imagen, un fragmento, el máster o la pista de audio con Remotion."
---

# De la muestra al máster

Lista las composiciones y confirma dimensiones, fps, duración y props. Sustituye Pieza por el ID elegido y usa archivos nuevos en una carpeta de salida del proyecto. Para una pieza de al menos 60 cuadros ejecuta solo las variantes necesarias.

```sh
npx --no-install remotion compositions
npx --no-install remotion still Pieza out/corte.png --frame=30
npx --no-install remotion render Pieza out/prueba.mp4 --frames=24-59
npx --no-install remotion render Pieza out/master.mp4 --codec=h264
npx --no-install remotion render Pieza out/mezcla.wav --codec=wav
ffprobe -v error -show_streams -show_format -of json out/master.mp4
```

Mantén el mismo archivo de props en todas las pasadas si la composición lo usa. Revisa el fotograma anterior y posterior a cada corte, el último cuadro y el audio a velocidad normal. Si falla el render paralelo, repite el fragmento con `--concurrency=1` y registra el primer cuadro afectado.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-render --install
python scripts/setup.py originals --skill remotion-render --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-render). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
