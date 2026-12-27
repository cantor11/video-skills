---
name: qwen3-tts
description: Qwen3-TTS (QwenLM/Qwen3-TTS, Apache 2.0) — local GPU expressive speech synthesis supporting native Spanish and 9 other languages with natural-language VoiceDesign emotional acting instructions and 3-second zero-shot voice cloning.
---

# Qwen3-TTS Expressive Local Voice Engine (`QwenLM/Qwen3-TTS`)

Upstream repository: `https://github.com/QwenLM/Qwen3-TTS`
Model (VoiceDesign): `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (~4 GB VRAM in bfloat16/float16 — runs cleanly on RTX 3070 8GB).

Use only authorized voices and recordings. Confirm consent before cloning.

## When to Use This Skill
- **Default local GPU engine for expressive Spanish & multilingual acting** (whispers, horror tension, sarcasm, excitement, dynamic pacing) without sounding flat or robotic and without needing a pre-recorded reference audio clip.
- For cloning a specific human reference audio in 600+ languages at 40x speed, pair with `../omnivoice/SKILL.md`.

## Installation (Python 3.10-3.12 + CUDA GPU)
```bash
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu124
pip install -U qwen-tts soundfile faster-whisper
```

## Core Python Pattern (Expressive Spanish VoiceDesign)
```python
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel

model = Qwen3TTSModel.from_pretrained(
    "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",
    device_map="cuda:0",
    dtype=torch.bfloat16,
)

wavs, sr = model.generate_voice_design(
    text="No me encerraron aqui por robar... me encerraron por lo que vi detras del espejo.",
    language="Spanish",
    instruct="Voz masculina grave y rasposa, susurrando con miedo real y paranoia, pausas tensas, narrativa de terror psicologico.",
)
sf.write("line_01.wav", wavs[0], sr)
```

## Best Practices for Consistent Multi-Line Narration
- Generate the anchor character voice on line 1 with `VoiceDesign` (or keep identical core timbre descriptors across all lines while varying ONLY the emotional state: whisper -> tense -> trembling -> dead-calm).
- Align word timestamps cleanly with `faster-whisper` (`word_timestamps=True`) to drive frame-accurate captions and per-sentence character poses.
