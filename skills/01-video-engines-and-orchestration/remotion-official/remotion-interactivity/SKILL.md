---
name: remotion-interactivity
description: "Preparar capas con controles que el editor pueda modificar en Remotion Studio."
---

# Qué se puede editar

Elige una unidad por selección. Si un editor puede desplazar la firma sin mover la entrevista, coloca la firma en una `Sequence` con nombre, inicio y duración propios. Mantén unido el icono que debe moverse con la firma. Deja la voz en la línea de tiempo principal.

En las versiones con `Interactive`, usa un elemento editable como `Interactive.Div` y valores de estilo explícitos en cada instancia. Para un componente propio, define el esquema de `Interactive.create()` con texto, color y límites de tamaño. Pon valores por defecto legibles. Reserva los datos calculados para lo que deba seguir dependiendo de la fuente. En versiones anteriores expón el contenido como props de la composición.

En Studio selecciona una instancia, modifica el nombre, recórtala diez cuadros y verifica que las demás conservan su posición. Reabre el proyecto y contrasta el resultado con una imagen exportada. Indica qué controles son editables y qué datos se regeneran.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-interactivity --install
python scripts/setup.py originals --skill remotion-interactivity --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-interactivity). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
