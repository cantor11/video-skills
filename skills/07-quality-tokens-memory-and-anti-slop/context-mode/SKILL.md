---
name: context-mode
description: "Consultar por fragmentos registros extensos, resultados de ffprobe y transcripciones de producción."
---

# Context-Mode

Trabaja dentro del proyecto. Filtra datos privados antes de indexar. Asigna una etiqueta por render y conserva el archivo original para que cada hallazgo se pueda contrastar.

Si Context Mode ya está disponible, comprueba los nombres de las herramientas expuestas. Indexa el registro con `ctx_index` y consulta `ctx_search` por código de error, nombre de composición y tiempo. Pide el contexto cercano a la primera incidencia. Contrasta la última con el estado de salida.

Sin el complemento, filtra localmente con `rg -n -C 3 -i "error|failed|non-monoton|missing|timeout" render.log`. Resume solo causa probable, líneas de evidencia, comando afectado y siguiente prueba. Conserva las rutas relativas y evita enviar el registro completo a un servicio externo.

[Proyecto de referencia y herramientas opcionales](https://github.com/mksglu/context-mode/tree/8733ce4b1bdbecb422049979792a51c7014f6b23). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
