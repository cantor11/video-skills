---
name: agent-wrapped
description: "Preparar un vídeo personal de resumen de actividad con datos autorizados y HyperFrames."
disable-model-invocation: true
---

# Una retrospectiva en cuatro planos

Trabaja con un resumen facilitado por su dueño. Pide periodo, plataforma, totales agregados, un hito y una anécdota que pueda publicarse. Si hay varias fuentes, cuenta una sesión una sola vez con su plataforma e identificador. Mantén la tabla original fuera del proyecto. Descarta nombres de clientes, rutas, conversaciones y horas exactas salvo consentimiento. Omite métricas sin evidencia.

En una composición de 1080 por 1920 a 30 fps monta una apertura de 60 cuadros, un gráfico de actividad de 120, una pequeña historia de 180 y una tarjeta final de 90. Anima cada barra desde cero al valor observado, con una escala común. Sincroniza la aparición de las palabras con la narración. Da tiempo para leer el resultado y conserva el último cuadro como cartel.

Usa [HyperFrames](../hyperframes/SKILL.md) para exportar. Compara cada cifra con el resumen, revisa el texto en móvil y comprueba que los archivos de entrega solo contengan los recursos del vídeo. Esta versión prescinde del lector automático de historiales, la telemetría y los recursos alojados.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill agent-wrapped --install
python scripts/setup.py originals --skill agent-wrapped --path
```

[Fuente y recursos de heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/b0fcf3c54573ed78b58d3e286a56da6b8136d701/skills/community/agent-wrapped). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
