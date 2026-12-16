---
name: openmontage-router
description: OpenMontage (OpenMontageInc/OpenMontage) — end-to-end agentic video production studio with 12 YAML production pipelines, zero-key local/archival paths, and modular production knowledge skills.
---

# OpenMontage Studio Router (`OpenMontageInc/OpenMontage`)

Upstream repository: `https://github.com/OpenMontageInc/OpenMontage`

## When to Use This Skill
- End-to-end multi-stage video production (research -> script -> storyboard -> asset sourcing/generation -> voiceover -> Remotion/HyperFrames assembly -> final render).
- Documentary montages, animated explainers, trailers, or podcast clips using either zero-key local pipelines (Piper TTS, FFmpeg, Archive.org/Wikimedia) or multi-provider APIs.

## Files Included in This Directory
- `AGENT_GUIDE.md` & `AGENTS.md` & `CLAUDE.md`: Master agent operating protocol for running OpenMontage pipelines.
- `pipeline_defs/`: Declarative YAML production pipeline definitions.
- `skills/`: Modular stage-by-stage agent knowledge files (Markdown).
- `styles/`: Visual style definitions.
- `schemas/`: JSON/YAML validation schemas.
- `PROMPT_GALLERY.md`: Reference production prompts.

## Local Execution Setup
This directory stores OpenMontage's agent skills, pipeline definitions, styles, and schemas. To execute Python tools locally, clone the full runtime (`git clone https://github.com/OpenMontageInc/OpenMontage.git && make setup`) and follow `AGENT_GUIDE.md`.
