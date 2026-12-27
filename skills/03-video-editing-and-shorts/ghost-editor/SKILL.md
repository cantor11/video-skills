---
name: ghost-editor
description: "Convertir una grabación a cámara en un reel vertical con selección de tomas, cortes y apoyos visuales."
---

# Ghost Editor

Trabaja con una copia local. Inspecciona orientación, fps y pistas con ffprobe. Obtén una transcripción por palabra con Faster-Whisper y conserva el tiempo original de cada intento.

1. Agrupa repeticiones por idea. Elige una toma por frase según claridad, mirada y entonación. Deja márgenes de respiración y registra los intervalos de origen en una lista de edición.
2. Ensambla el corte hablado y escúchalo sin imagen. Ajusta pausas y crea fundidos cortos solo donde haya chasquidos. Calcula el mapa de tiempos del montaje.
3. Reencuadra a 9:16 siguiendo al sujeto con una zona de tolerancia. Usa planos de apoyo para cubrir saltos visibles. Lleva los subtítulos al nuevo mapa y evita tapar ojos, boca y controles de la plataforma.
4. Exporta una vista previa, una tabla de cortes y SRT. Revisa el inicio de cada frase y la sincronía al final. Guarda la versión aprobada localmente.

Las recetas completas del editor están en el proyecto de referencia. Para preparar una publicación solicitada abre [Zernio](zernio/SKILL.md) después de aprobar el máster.

[Proyecto de referencia y herramientas opcionales](https://github.com/kurbaitaev/ghost-editor/tree/daff16f62155f4d21877700dcc69c5b0bfb5a48f). Esta guía de estudio se puede consultar sin instalar el proyecto externo.
