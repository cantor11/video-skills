---
name: mode-creator
description: "Diseñar y validar un modo de observación para una instalación de Claude-Mem."
disable-model-invocation: true
---

# Modo por proyecto

Recoge tres ejemplos sintéticos de eventos que deban recordarse y dos que deban descartarse. Define un nombre estable, categorías de observación, etiquetas y exclusiones. En producción audiovisual, un cambio de montaje puede guardar el identificador de plano y el motivo editorial sin incluir el contenido del cliente.

Consulta el esquema de modos de la versión instalada. Parte de una copia de un modo compatible en una carpeta de prueba. Comprueba campos obligatorios, identificadores únicos y el filtrado de los cinco ejemplos. Revisa el diff sin cambiar el modo global.

Para una activación solicitada usa [set-mode](../set-mode/SKILL.md) en el proyecto elegido. Conserva la selección anterior, prueba una observación inocua en una sesión nueva y restaura el modo si no se cumple el filtro. Configurar alertas, bots o envíos externos requiere una solicitud independiente.

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/mode-creator)
