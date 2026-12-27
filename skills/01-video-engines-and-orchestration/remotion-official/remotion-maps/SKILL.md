---
name: remotion-maps
description: "Animar una cámara o un recorrido sobre cartografía en Remotion."
---

# Trazar una ruta sin saltos

Para una vista fija exporta un mapa autorizado y guarda su proyección, límites y dimensiones. Para una cámara dinámica usa la proyección del propio motor para convertir cada par longitud y latitud a píxeles. Comprueba dos hitos en extremos opuestos. Corta los tramos que crucen el antimeridiano antes de interpolar.

Calcula las longitudes acumuladas de la ruta en el espacio de la animación. Para el cuadro f de N usa `p = f / Math.max(1, N - 1)` y busca el tramo cuya distancia incluye `p * longitudTotal`. Interpola dentro de ese tramo. Ignora los tramos de longitud cero. Para un único camino SVG con cámara fija usa la longitud total como `strokeDasharray` y la fracción pendiente como `strokeDashoffset`.

Espera a que se carguen las teselas antes de capturar cada posición. Revisa salida, giro más cerrado y llegada. Conserva la atribución visible y evita incluir credenciales de mapas en el código o el render.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-maps --install
python scripts/setup.py originals --skill remotion-maps --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-maps). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
