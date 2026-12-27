---
name: remotion-license
description: "Preparar la comprobación de licencia de Remotion según quién produce y distribuye el vídeo."
disable-model-invocation: true
---

# Ficha de uso

Registra la entidad que ejecuta Remotion, el tamaño del equipo, la versión, el cliente y la modalidad de uso. Distingue la entrega de un archivo final de ofrecer un servicio que genera vídeos para usuarios. Para una plataforma anota dónde se renderiza y quién opera los servidores.

Consulta los [términos del proveedor](https://www.remotion.dev/license) y la licencia que acompaña a la versión instalada. Guarda referencia, fecha, supuesto aplicable y preguntas abiertas. Revisa por separado música, fuentes, mapas y plantillas. Si el caso no encaja, prepara una consulta al proveedor para el responsable de la entrega.

Entrega la ficha con cada condición pendiente y su responsable. Mantén fuera del repositorio cualquier contrato, factura o clave. Esta revisión no autoriza compras ni aceptación de términos.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-license --install
python scripts/setup.py originals --skill remotion-license --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-license). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
