---
name: version-bump
description: "Preparar una versión del repositorio thedotmack/claude-mem y comprobar la coherencia de sus paquetes."
disable-model-invocation: true
---

# Versión del complemento Claude-Mem

Verifica el remoto del repositorio fuente y el último tag publicado. Este procedimiento se aplica al desarrollo del complemento. En una copia limpia identifica cambios desde ese tag, clasifica incompatibilidades y propone versión semántica y notas.

Localiza la versión anterior en los manifiestos de paquete, plugin, marketplace, OpenClaw y registro MCP, incluido server.json. Actualiza los campos aplicables y regenera el bloqueo con el gestor del proyecto. Revisa el diff para separar números de versión de ejemplos históricos. Ejecuta las pruebas y la construcción del proyecto y verifica el contenido del paquete.

Antes de publicar comprueba la autorización sobre la rama, la etiqueta y el registro. Si la etiqueta ya existe coteja el commit y detente ante diferencias. Usa el flujo de release del proyecto una sola vez y confirma en el registro versión y procedencia antes de actualizar el canal promovido. Informa de cualquier fallo sin mover etiquetas.

Para generar un resumen local desde el JSON de versiones de GitHub usa [el generador corregido](scripts/changelog.py) con Python y el archivo como argumento. El auxiliar original generate_changelog.js contiene saltos de línea inválidos en cadenas. En una publicación real usa el comando de mantenimiento del repositorio fuente.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill version-bump --install
python scripts/setup.py originals --skill version-bump --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/version-bump). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
