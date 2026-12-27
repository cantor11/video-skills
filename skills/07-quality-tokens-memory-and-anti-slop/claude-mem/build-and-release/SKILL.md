---
name: build-and-release
description: "Claude-Mem. Fully automate building and releasing a coding task."
disable-model-invocation: true
---

> Adaptación de video-skills. Usa el complemento instalado en el proyecto autorizado. Conserva los datos personales en local. La guía no concede permisos para delegar, instalar, sincronizar, compartir o publicar. Omite esas operaciones si quedan fuera del encargo.

# Build and Release

Work in the approved source repository. Check the requested scope and test results before each step. Stop at a release plan unless publication of that version was requested.

Use these claude-mem skills in order:

1. `build`
2. If authorized, merge the reviewed PR after its checks pass and continue from updated main.
3. `release`

Task: $ARGUMENTS

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/build-and-release)
