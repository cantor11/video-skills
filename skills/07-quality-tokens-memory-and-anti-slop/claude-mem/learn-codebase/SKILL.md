---
name: learn-codebase
description: "Estudiar el código de un proyecto por módulos y registrar la cobertura de lectura."
disable-model-invocation: true
---

# Mapa de lectura

Parte de las instrucciones del proyecto y el listado de archivos versionados. Clasifica entradas, lógica, adaptadores, persistencia, pruebas y documentación. Excluye secretos, archivos ignorados, dependencias instaladas y salidas generadas. Identifica qué lenguaje y comando corresponden a cada entrada.

Sigue una petición real desde la interfaz hasta el resultado y recorre las pruebas que la ejercitan. Para una lectura exhaustiva divide cada archivo de código del alcance en bloques y marca el último rango leído. Anota dependencias entre módulos y decisiones que se apoyen en rutas concretas.

Devuelve un mapa del recorrido con una tabla de cobertura. Separa el comportamiento observado de las inferencias y deja constancia de los módulos pendientes.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill learn-codebase --install
python scripts/setup.py originals --skill learn-codebase --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/learn-codebase). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
