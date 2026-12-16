---
name: omnivoice
description: OmniVoice (k2-fsa/OmniVoice) — lightweight local GPU/CPU Python TTS engine supporting 600+ languages, zero-shot voice cloning (3-10s reference audio), and attribute-based voice design at up to 40x real-time speed.
---

# OmniVoice Local TTS & Voice Cloning (`k2-fsa/OmniVoice`)

Upstream repository: `https://github.com/k2-fsa/OmniVoice`
Local source included in this folder (`omnivoice/`, `docs/`, `examples/`, `README.md`).

## When to Use This Skill
- Highest-efficiency local Python TTS engine for agentic video pipelines (lightweight 1.3 MB codebase, RTF down to 0.025 on NVIDIA CUDA GPUs like RTX 3070 8GB, zero cloud API fees).
- **Voice Cloning (Recommended for Spanish & non-English)**: pass a 3-10 second clean reference WAV in the same language (`ref_audio` + `ref_text`) for highly expressive, natural narration.
- **Voice Design**: attribute-prompted synthesis (`instruct="female, young adult, expressive, warm"`) — trained primarily on English/Chinese, generalizes to other languages.
- For a full desktop GUI studio wrapping OmniVoice + dubbing + audiobooks, see `../voicestudio/skills/voicestudio/SKILL.md`.

## Installation (Dedicated Virtualenv with CUDA)
```bash
pip install torch==2.8.0+cu128 torchaudio==2.8.0+cu128 --extra-index-url https://download.pytorch.org/whl/cu128
pip install omnivoice soundfile
```

## Core Python Patterns

### 1. Zero-Shot Voice Cloning (Most Stable for Expressive Spanish)
```python
from omnivoice import OmniVoice
import soundfile as sf
import torch

model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cuda:0", dtype=torch.float16)
prompt = model.create_voice_clone_prompt(ref_audio="ref_female_es.wav", ref_text="Transcripcion exacta del clip de referencia.")
prompt.save("voice_es_female.pt")

audio = model.generate(text="Tu setup no se ve mal por tu PC.", voice_clone_prompt=prompt)
sf.write("line_01.wav", audio[0], 24000)
```

### 2. Attribute Voice Design (No Reference Audio Needed)
```python
audio = model.generate(
    text="Stop buying RGB strips. One warm light bar changes everything.",
    instruct="female, young adult, energetic, clear",
)
sf.write("line_01.wav", audio[0], 24000)
```
