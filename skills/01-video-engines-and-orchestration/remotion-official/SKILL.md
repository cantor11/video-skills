---
name: remotion-official
description: "Componer y renderizar vídeos reproducibles con React y Remotion. Usar para secuencias, recursos, subtítulos y exportación."
---

# Remotion Official Skills

1. En el proyecto de vídeo identifica el componente raíz, el ID de composición y los parámetros de entrada. Fija ancho, alto, fps y duración en fotogramas. Convierte cada límite de tiempo con `Math.round(segundos * fps)` y calcula la longitud por diferencia entre límites para evitar deriva.
2. En React, usa `useCurrentFrame()` y `useVideoConfig()`. El fotograma dentro de `Sequence` es relativo al inicio de esa secuencia. Mantén la animación como función del fotograma. Precarga los recursos y usa fuentes locales. Evita relojes, aleatoriedad sin semilla y transiciones CSS.
3. Monta voz y música en la composición principal. Ajusta los subtítulos a los tiempos de la grabación final. Comprueba a tamaño móvil las líneas largas.
4. Desde la raíz del proyecto con Remotion instalado, lista las composiciones con `npx --no-install remotion compositions`. Sustituye `Pieza` por el ID real.

```sh
npx --no-install remotion still Pieza out/muestra.png --frame=0
npx --no-install remotion render Pieza out/pieza.mp4
ffprobe -v error -show_streams -show_format -of json out/pieza.mp4
```

Repite el still en las entradas y salidas de cada corte. Revisa el último cuadro válido (duración menos uno), la mezcla y la duración de la exportación. Consulta el [selector de tareas](remotion-best-practices/SKILL.md) para elegir entre las especialidades del paquete.

[Proyecto de referencia y herramientas opcionales](https://github.com/remotion-dev/skills/tree/2d814248b8204fd4ee081ec67a8d334f020a3b88). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
