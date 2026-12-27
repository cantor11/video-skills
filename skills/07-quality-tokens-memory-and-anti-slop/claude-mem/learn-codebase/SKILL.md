---
name: learn-codebase
description: "Estudiar el código de un proyecto por módulos y registrar la cobertura de lectura."
disable-model-invocation: true
---

# Mapa de lectura

Parte de las instrucciones del proyecto y el listado de archivos versionados. Clasifica entradas, lógica, adaptadores, persistencia, pruebas y documentación. Excluye secretos, archivos ignorados, dependencias instaladas y salidas generadas. Identifica qué lenguaje y comando corresponden a cada entrada.

Sigue una petición real desde la interfaz hasta el resultado y recorre las pruebas que la ejercitan. Para una lectura exhaustiva divide cada archivo de código del alcance en bloques y marca el último rango leído. Anota dependencias entre módulos y decisiones que se apoyen en rutas concretas.

Devuelve un mapa del recorrido con una tabla de cobertura. Separa el comportamiento observado de las inferencias y deja constancia de los módulos pendientes.

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820/plugin/skills/learn-codebase)
