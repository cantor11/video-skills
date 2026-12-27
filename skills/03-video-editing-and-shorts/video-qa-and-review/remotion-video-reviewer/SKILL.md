---
name: remotion-video-reviewer
description: "Revisar una composición Remotion contra su especificación y entregar incidencias por fotograma."
---

# Video QA & Review Suite

Registra el ID de composición, las propiedades, resolución, fps y cuadro final esperado. Compara el render con la lista aprobada de escenas. Para cada cambio en f extrae f−1, f y f+1 dentro del intervalo válido. Revisa también mitad y último cuadro de cada sección.

Comprueba texto cortado, imágenes sin cargar, saltos de escala, fundidos que nunca terminan y valores de interpolación fuera de rango. Repite el mismo cuadro dos veces para detectar entradas aleatorias. Reproduce el MP4 con audio y contrasta palabras, rótulos y percusión.

Devuelve una tabla con gravedad, tiempo, cuadro, resultado esperado, observación y corrección verificable. Repite la prueba tras corregir. Marca explícitamente lo que no se pudo ver u oír.

[Proyecto de referencia y herramientas opcionales](https://github.com/ncklrs/startup-os-skills/tree/916259640e86c4cdb64e69a2aee35e78a638a487). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
