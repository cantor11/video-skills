---
name: remotion-upgrade
description: "Actualizar paquetes Remotion de un proyecto conservando compatibilidad y cambios del usuario."
disable-model-invocation: true
---

# Actualización comprobable

Antes de actualizar guarda las versiones resueltas, el gestor de paquetes y una imagen de referencia. Identifica todos los espacios de trabajo que comparten la instalación. Lee los cambios incompatibles entre las versiones de origen y destino.

```sh
npx --no-install remotion versions
npx --no-install remotion upgrade --help
```

Si se pidió actualizar a la versión ofrecida por esa CLI y admite la opción, usa `npx --no-install remotion upgrade --skip-skills`. En otro caso fija la misma versión elegida para remotion y los paquetes @remotion del proyecto. Regenera el bloqueo con su gestor habitual. Conserva los ajustes del agente y las guías del catálogo.

Repite el listado de versiones y el chequeo de tipos. Compara el mismo cuadro y un render corto con audio. Ante una regresión revierte únicamente las modificaciones de esta actualización y documenta el paquete afectado.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-upgrade --install
python scripts/setup.py originals --skill remotion-upgrade --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-upgrade). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
