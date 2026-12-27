---
name: remotion-studio
description: "Abrir Remotion Studio y comprobar cambios de montaje en la línea de tiempo."
---

# Revisión de montaje

Desde el proyecto local con la CLI instalada ejecuta `npx --no-install remotion studio`. Si ya hay una sesión del mismo proyecto, reutilízala. Selecciona la composición por ID y registra las props de prueba. Mantén la vista previa en el equipo de trabajo.

Recorre la línea de tiempo por cortes. En cada uno alterna el último cuadro de salida y el primero de entrada. Reproduce después con audio desde dos segundos antes para detectar pausas o ataques duplicados. Contrasta el encuadre al tamaño de destino y al tamaño de teléfono.

Cuando se edite una capa comprueba el diff de JSX o props y conserva los cambios simultáneos del usuario. Recarga la composición y exporta el cuadro elegido con [la CLI](../remotion-render/SKILL.md). Si difiere, contrasta props, fuentes y carga de recursos.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-studio --install
python scripts/setup.py originals --skill remotion-studio --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-studio). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
