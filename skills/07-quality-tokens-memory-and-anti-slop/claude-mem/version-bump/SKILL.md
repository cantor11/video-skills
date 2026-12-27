---
name: version-bump
description: "Preparar una versión del repositorio thedotmack/claude-mem y comprobar la coherencia de sus paquetes."
disable-model-invocation: true
---

# Versión del complemento Claude-Mem

Verifica el remoto del repositorio fuente y el último tag publicado. Este procedimiento se aplica al desarrollo del complemento. En una copia limpia identifica cambios desde ese tag, clasifica incompatibilidades y propone versión semántica y notas.

Localiza la versión anterior en los manifiestos de paquete, plugin, marketplace, OpenClaw y registro MCP, incluido server.json. Actualiza los campos aplicables y regenera el bloqueo con el gestor del proyecto. Revisa el diff para separar números de versión de ejemplos históricos. Ejecuta las pruebas y la construcción del proyecto y verifica el contenido del paquete.

Antes de publicar comprueba la autorización sobre la rama, la etiqueta y el registro. Si la etiqueta ya existe coteja el commit y detente ante diferencias. Usa el flujo de release del proyecto una sola vez y confirma en el registro versión y procedencia antes de actualizar el canal promovido. Informa de cualquier fallo sin mover etiquetas.

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/version-bump)
