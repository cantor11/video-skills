---
name: remotion-elements
description: "Evaluar e incorporar un componente de una biblioteca de Remotion Elements."
---

# Integrar un elemento compartido

Localiza el ID de composición y el efecto que falta. Revisa primero los componentes locales. Para un candidato del [directorio de bibliotecas](https://www.remotion.dev/elements/libraries.md), comprueba autoría, permiso de uso, dependencias nuevas, fuentes y peticiones de red.

Desde el proyecto, si la versión admite Elements, sustituye la URL y el ID en la simulación.

```sh
npx --no-install remotion elements use "URL_DEL_ELEMENTO" --composition Pieza --dry-run
```

Revisa qué rutas se escribirían. Si se solicitó instalarlo y el plan es correcto, repite sin `--dry-run` en una rama de trabajo. Conserva las personalizaciones previas y registra la procedencia de la copia editable. Prueba el elemento aislado y en la escena de destino con dos tamaños de texto. Confirma que la segunda incorporación reutiliza el componente existente.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-elements --install
python scripts/setup.py originals --skill remotion-elements --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-elements). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
