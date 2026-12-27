---
name: remotion-saas
description: "Integrar previsualización y trabajos de render de Remotion en una aplicación multiusuario."
---

# Un contrato entre vista previa y exportación

Define un esquema de props que incluya versión de plantilla, referencias a medios, idioma y duración permitida. Valida límites en servidor. Usa la misma composición con `@remotion/player` en el cliente y el renderizador elegido en el servidor. Envía identificadores de recursos autorizados y resuelve cada uno dentro de la cuenta propietaria.

Asocia cada solicitud a cuenta, versión y props normalizadas. Si se repite el mismo intento devuelve el trabajo existente. Separa en cola, ejecución, terminado, cancelado y fallo. Limita concurrencia, memoria y duración por trabajo. Conserva el resultado en almacenamiento privado con acceso temporal.

Prueba una solicitud doble, una cancelación y un recurso ajeno. Comprueba que se genera un solo máster, que se libera el trabajo cancelado y que el recurso ajeno nunca entra al render. Compara un cuadro del Player con la exportación.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill remotion-saas --install
python scripts/setup.py originals --skill remotion-saas --path
```

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-saas). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
