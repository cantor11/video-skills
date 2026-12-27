---
name: using-superpowers
description: "Escoger una metodología de Superpowers para un encargo concreto de desarrollo."
---

# Elegir el siguiente paso

Identifica el resultado solicitado y qué prueba lo demostraría. Si la tarea ya está delimitada, abre únicamente el módulo correspondiente.

- Para resolver requisitos abiertos usa [brainstorming](../brainstorming/SKILL.md) y deja constancia de las decisiones.
- Si hay varios cambios dependientes, prepara un [plan](../writing-plans/SKILL.md) con rutas, pruebas y orden de ejecución.
- Ante un fallo reproducible empieza por [diagnóstico](../systematic-debugging/SKILL.md). Aísla la causa antes de modificar código.
- Para terminar contrasta la evidencia con [verificación](../verification-before-completion/SKILL.md).

Si otra guía ya cubre el paso, continúa con ella. Conserva los límites de la solicitud sobre delegación, cambios en disco y publicación. La consulta termina con la tarea.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill using-superpowers --install
python scripts/setup.py originals --skill using-superpowers --path
```

[Fuente y recursos de obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
