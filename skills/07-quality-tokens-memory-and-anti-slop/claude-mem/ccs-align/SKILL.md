---
name: ccs-align
description: "Contrastar reglas de proyecto y observaciones de un espacio CCS Align en Claude-Mem."
disable-model-invocation: true
---

# Revisión puntual del espacio

En la instalación local autorizada comprueba el estado del trabajador y el espacio activo. Busca observaciones relevantes, revisa su línea temporal y solicita únicamente los identificadores pertinentes. Descarta observaciones excluidas y agrupa las repetidas por ID.

Compara las reglas generales, del proyecto y del espacio. Para cada contradicción registra la ubicación y si se trata de una excepción, un permiso frente a una prohibición, una versión obsoleta o una marca temporal incoherente. Genera una tabla de diferencias sin copiar texto privado.

Si se pidió actualizar la caché intermedia, prepara una versión aparte, comprueba los identificadores excluidos y sustituye únicamente esa caché bajo bloqueo. Repite la consulta para verificar que no se agregan duplicados. Conserva el diario original y evita programar tareas recurrentes.

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/ccs-align)
