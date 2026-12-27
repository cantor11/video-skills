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

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-elements)
