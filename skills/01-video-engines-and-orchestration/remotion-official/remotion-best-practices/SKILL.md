---
name: remotion-best-practices
description: "Elegir el flujo de Remotion y revisar una composición antes de producirla."
---

# Ruta de trabajo por entrega

Para un proyecto vacío empieza por [crear](../remotion-create/SKILL.md). En uno existente identifica la entrada, la composición y el origen de sus props. Conserva una muestra inicial y anota el fotograma, los datos y las versiones que la generaron.

| Necesidad | Guía | Evidencia mínima |
|---|---|---|
| Corregir movimiento | [JSX y tiempos](../remotion-markup/SKILL.md) | Misma imagen al saltar al mismo cuadro |
| Dejar controles al editor | [Interactividad](../remotion-interactivity/SKILL.md) | Un cambio independiente por capa |
| Sincronizar texto | [Subtítulos](../remotion-captions/SKILL.md) | Primera y última palabra contra la voz |
| Entregar un máster | [Exportar](../remotion-render/SKILL.md) | Metadatos, corte difícil y final reproducidos |

Si el resultado difiere entre vista previa y render, usa las mismas props y renderiza un solo cuadro. Aísla fuentes, recursos pendientes y lecturas del reloj antes de cambiar la animación.

[Fuente y recursos de remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a/skills/remotion-best-practices)
