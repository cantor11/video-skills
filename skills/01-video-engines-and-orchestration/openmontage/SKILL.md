---
name: openmontage-router
description: OpenMontage (OpenMontageInc/OpenMontage) — end-to-end agentic video production studio with YAML production pipelines, zero-key local/archival paths, and modular production knowledge skills.
---

# OpenMontage Studio Router (`OpenMontageInc/OpenMontage`)

Upstream repository: `https://github.com/OpenMontageInc/OpenMontage`

## When to Use This Skill
- End-to-end multi-stage video production (research -> script -> storyboard -> asset sourcing/generation -> voiceover -> Remotion/HyperFrames assembly -> final render).
- Documentary montages, animated explainers, trailers, or podcast clips using either zero-key local pipelines (Piper TTS, FFmpeg, Archive.org/Wikimedia) or multi-provider APIs.

## Plan de ejecución

Elige en el repositorio de referencia una definición de pipeline que corresponda al formato. Anota los recursos locales, etapas que necesitan red y permisos del material. Deja las integraciones externas desactivadas salvo petición expresa.

1. Fija el texto, la duración, la voz y el destino. Prepara un guion técnico por planos.
2. Registra para cada plano su ID, entrada, salida, recurso, licencia y pista de audio. Cierra una muestra antes de procesar el resto.
3. Ensambla el vídeo, revisa los cambios de plano y valida el archivo exportado. Conserva las notas de producción y las versiones de los recursos en el proyecto.

Los motores, definiciones YAML y modelos pertenecen al proyecto externo. Para localizar la revisión consulta el manifiesto con `python scripts/setup.py --only openmontage --sources`.
