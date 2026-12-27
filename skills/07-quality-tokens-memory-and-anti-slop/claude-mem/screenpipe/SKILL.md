---
name: screenpipe
description: "Recuperar un dato concreto de una grabación local autorizada de Screenpipe."
disable-model-invocation: true
---

# Consulta acotada de pantalla o voz

Define la aplicación, el término, el intervalo y la zona horaria. Usa la búsqueda de la instalación local del titular. Empieza por texto de pantalla y limita el número de resultados. Consulta audio solo si está incluido en la autorización. No inicies una grabación ni amplíes permisos del sistema.

Revisa los instantes inmediatamente anteriores y posteriores al resultado. Deduplica cuadros contiguos con el mismo texto y distingue texto visto de palabras escuchadas. Si la transcripción es dudosa informa de la incertidumbre. Omite datos de terceros y credenciales.

Devuelve la respuesta con hora y aplicación, sin exportar capturas. Si se pide conservar una nota en Claude-Mem, presenta el extracto mínimo, confirma el proyecto de destino y comprueba que esa nota no exista antes de guardarla.

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/screenpipe)
