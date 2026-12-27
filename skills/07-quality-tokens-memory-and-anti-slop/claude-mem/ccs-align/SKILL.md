---
name: ccs-align
description: "Contrastar reglas de proyecto y observaciones de un espacio CCS Align en Claude-Mem."
disable-model-invocation: true
---

# Revisión puntual del espacio

En la instalación local autorizada comprueba el estado del trabajador y el espacio activo. Busca observaciones relevantes, revisa su línea temporal y solicita únicamente los identificadores pertinentes. Descarta observaciones excluidas y agrupa las repetidas por ID.

Compara las reglas generales, del proyecto y del espacio. Para cada contradicción registra la ubicación y si se trata de una excepción, un permiso frente a una prohibición, una versión obsoleta o una marca temporal incoherente. Genera una tabla de diferencias sin copiar texto privado.

Si se pidió actualizar la caché intermedia, prepara una versión aparte, comprueba los identificadores excluidos y sustituye únicamente esa caché bajo bloqueo. Repite la consulta para verificar que no se agregan duplicados. Conserva el diario original y evita programar tareas recurrentes.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill ccs-align --install
python scripts/setup.py originals --skill ccs-align --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/ccs-align). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
