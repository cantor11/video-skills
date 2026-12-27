---
name: wowerpoint
description: "Convertir un documento autorizado en una presentación narrativa ilustrada para NotebookLM."
disable-model-invocation: true
---

# Del documento a diapositivas

Delimita público, objetivo y documento de origen. Extrae la conclusión principal y dos o tres evidencias por sección con su referencia. Crea una secuencia de apertura, problema, evidencia, propuesta y cierre. Asigna a cada diapositiva un título que exprese la idea, una ilustración sencilla de contornos redondeados y una frase de apoyo.

Entrega un guion local si el material debe permanecer en el equipo. Para usar NotebookLM verifica autorización para enviar el documento a la cuenta elegida. En un cuaderno dedicado selecciona únicamente la fuente aprobada y solicita una presentación ilustrada con la secuencia anterior. Mantén visibles las unidades y los límites de las cifras.

Comprueba la exportación página a página, contrasta los números con el documento, revisa contraste y legibilidad y deja constancia de cualquier diapositiva pendiente de corregir. Conserva el archivo de salida en el destino solicitado.

## Recursos originales

Desde la raíz de video-skills, prepara la fuente y el entorno de herramientas fuera de la biblioteca. El segundo comando devuelve el directorio verificado de esta guía.

```sh
python scripts/setup.py originals --skill wowerpoint --install
python scripts/setup.py originals --skill wowerpoint --path
```

[Fuente y recursos de thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/0a014ac62cbf1622d979b67ed099751238afab30/plugin/skills/wowerpoint). Consulta la matriz de dependencias en [el catálogo](https://github.com/cantor11/video-skills/blob/main/skills/README.md#originales) antes de ejecutar scripts. La guía original sirve de referencia y no otorga permisos sobre datos, servicios ni configuración.
