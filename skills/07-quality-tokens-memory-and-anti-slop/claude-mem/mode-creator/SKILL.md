---
name: mode-creator
description: "Diseñar y validar un modo de observación para una instalación de Claude-Mem."
disable-model-invocation: true
---

# Modo por proyecto

Recoge tres ejemplos sintéticos de eventos que deban recordarse y dos que deban descartarse. Define un nombre estable, categorías de observación, etiquetas y exclusiones. En producción audiovisual, un cambio de montaje puede guardar el identificador de plano y el motivo editorial sin incluir el contenido del cliente.

Consulta el esquema de modos de la versión instalada. Parte de una copia de un modo compatible en una carpeta de prueba. Comprueba campos obligatorios, identificadores únicos y el filtrado de los cinco ejemplos. Revisa el diff sin cambiar el modo global.

Para una activación solicitada usa [set-mode](../set-mode/SKILL.md) en el proyecto elegido. Conserva la selección anterior, prueba una observación inocua en una sesión nueva y restaura el modo si no se cumple el filtro. Configurar alertas, bots o envíos externos requiere una solicitud independiente.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill mode-creator --install
python scripts/setup.py originals --skill mode-creator --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/mode-creator). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
