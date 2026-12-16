---
name: faster-whisper-hub
description: Faster-Whisper (SYSTRAN/faster-whisper) CTranslate2 high-speed local speech-to-text hub with word-level timestamps and Silero VAD for video captioning and automated editing pipelines.
---

# Faster-Whisper High-Speed Transcription Hub (`SYSTRAN/faster-whisper`)

Upstream repository: `https://github.com/SYSTRAN/faster-whisper`
Bundled agent skill:
- `faster-whisper-skill/SKILL.md` (`theplasmak/faster-whisper`)

## When to Use This Skill
- Default choice for local transcription in video pipelines (up to 4x faster than `openai/whisper` at equal accuracy using CTranslate2 INT8/FP16 quantization).
- Generating exact word-level timestamps (`word_timestamps=True`) for animated word-by-word captions (Remotion / HyperFrames / `claude-shorts` / `ghost-editor`) and VAD-filtered speech segments.

## Core Python Pattern
```python
# pip install faster-whisper
from faster_whisper import WhisperModel

# GPU: device="cuda", compute_type="float16" (or "int8_float16")
# CPU: device="cpu", compute_type="int8"
model = WhisperModel("large-v3-turbo", device="cuda", compute_type="float16")
segments, info = model.transcribe(
    "input.mp4",
    beam_size=5,
    vad_filter=True,
    word_timestamps=True,
)
for seg in segments:
    for w in seg.words:
        print(f"{w.start:.2f}-{w.end:.2f}: {w.word}")
```
