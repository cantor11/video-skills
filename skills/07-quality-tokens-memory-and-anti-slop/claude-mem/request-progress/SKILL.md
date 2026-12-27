---
name: request-progress
description: "Reconstruir el avance de solicitudes de un proyecto sin contar varias veces sus seguimientos."
disable-model-invocation: true
---

# Avance por resultado

Empieza por los [objetivos](../owner-goals/SKILL.md) y una selección autorizada de conversaciones. Une sesiones cuando compartan el entregable y los criterios de aceptación. Abre otra solicitud cuando cambie el resultado esperado. Conserva la referencia a la petición inicial y la última corrección.

Por cada criterio registra la evidencia más reciente, como una prueba, una revisión o un commit. Etiqueta pendiente, en curso, bloqueado o verificado. Calcula la fracción de criterios verificados solo si el conjunto está definido. Una afirmación del agente sin evidencia queda pendiente de comprobar.

Presenta una fila por solicitud y agrupa por objetivo. Incluye siguiente acción y bloqueo. Repite la agrupación con el mismo intervalo y confirma que los totales no aumentan. Evita volcar el texto de las sesiones o modificar bases de datos.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill request-progress --install
python scripts/setup.py originals --skill request-progress --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/request-progress). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
