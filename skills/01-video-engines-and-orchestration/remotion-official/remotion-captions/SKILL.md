---
name: remotion-captions
description: "Importar subtítulos y sincronizar palabras con la voz en una composición React."
---

# Subtítulos que respetan los cortes

Conserva los tiempos del audio definitivo en milisegundos. Importa SRT con el lector de @remotion/captions de tu versión o transforma la transcripción al tipo `Caption`. Mantén los espacios al unir tokens. Para un bloque sin datos de confianza usa `confidence: null` y `timestampMs: null`.

```tsx
const frameAt = (ms: number) => Math.round(ms * fps / 1000);
const from = frameAt(cue.startMs);
const end = frameAt(cue.endMs);
return end > from ? (
  <Sequence from={from} durationInFrames={end - from}>
    <Rotulo texto={cue.text} />
  </Sequence>
) : null;
```

Agrupa palabras demasiado breves antes de convertirlas. Aplica el desplazamiento del audio una sola vez, en la secuencia madre. Dentro de un bloque, resta su inicio a los tiempos usados para destacar palabras. Revisa dos bloques contiguos cuadro a cuadro, el margen inferior en móvil y la pronunciación del último nombre propio.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-captions --install
python scripts/setup.py originals --skill remotion-captions --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-captions). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
