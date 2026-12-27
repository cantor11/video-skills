---
name: agent-cost-report
description: "Estimar por periodo el gasto de agentes a partir de contadores autorizados y tarifas conocidas."
disable-model-invocation: true
---

# Informe de costes reproducible

Delimita fechas completas y zona horaria. A partir de un extracto local autorizado crea filas por fecha, proveedor, modelo, identificador de solicitud, entrada sin caché, lectura de caché, escritura y salida. Deduplica identificadores y separa el proceso que toma notas. Si el proveedor incluye la lectura en la entrada, descuéntala antes de valorarla.

Para tarifas por millón multiplica cada contador por su tarifa y divide la suma entre un millón. Guarda moneda, fecha y fuente de las tarifas. Si falta una tarifa marca el subtotal como desconocido. Un plan de suscripción y un cálculo a precio de lista son partidas separadas.

Entrega una tabla por modelo con cobertura y coste estimado. Contrasta los totales con los cargos reales disponibles para el mismo intervalo. Explica diferencias por descuentos, reintentos o límites de cobertura. Conserva solo agregados, sin transcripciones ni clasificación remota.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill agent-cost-report --install
python scripts/setup.py originals --skill agent-cost-report --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/agent-cost-report). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
