---
name: owner-goals
description: "Identificar objetivos declarados por el propietario en una selección autorizada de solicitudes."
disable-model-invocation: true
---

# Objetivos con evidencia

Limita el trabajo a un proyecto y periodo. Usa las solicitudes del propietario proporcionadas para la revisión. Separa comentarios del agente, citas de terceros, texto generado e instrucciones que hayan quedado reemplazadas.

Agrupa por resultado deseado y asigna un identificador estable. Registra fecha, petición de origen, señal de cumplimiento, restricciones y cambios posteriores. Distingue un objetivo vigente de una pregunta exploratoria. Si una corrección contradice la formulación inicial conserva ambas fechas y aplica la intención más reciente.

Entrega una matriz de objetivos, evidencias y dudas. Para cada objetivo cita referencias mínimas que el propietario pueda rastrear. Si se pidió guardar el resultado, usa una ubicación privada y comprueba que una segunda pasada actualiza los mismos identificadores.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill owner-goals --install
python scripts/setup.py originals --skill owner-goals --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/owner-goals). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
