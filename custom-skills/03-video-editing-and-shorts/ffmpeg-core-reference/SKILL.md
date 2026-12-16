---
name: ffmpeg-core-reference
description: Core FFmpeg/FFprobe CLI reference for video transcoding, filtergraphs, audio loudness mastering, frame extraction, compositing, and deterministic platform exports. Companion engine reference for FFmpeg/FFmpeg alongside kajisho5/ffmpeg-skill and ychoi-kr/claude-ffmpeg-skill.
---

# FFmpeg Core Reference (`FFmpeg/FFmpeg`)

Upstream repository: `https://github.com/FFmpeg/FFmpeg`
Official docs: `https://ffmpeg.org/documentation.html`

## When to Use This Skill
- Low-level video/audio transcoding, muxing, demuxing, or custom `filter_complex` pipelines.
- Inspecting media streams (`ffprobe`) before editing, captioning, or rendering.
- Loudness normalization (EBU R128 `loudnorm`), alpha compositing, frame-sequence-to-MP4 assembly, or hardware-accelerated encoding.
- For high-level agentic editing contracts/MCP tools, prefer `../ffmpeg-skill-kajisho5/SKILL.md` or `../claude-ffmpeg-skill/SKILL.md`.

## Mandatory Pre-Flight Inspection
Always inspect source media before building filtergraphs:

```bash
ffprobe -v error -show_format -show_streams -of json input.mp4
```

Verify: `codec_name`, `width`, `height`, `r_frame_rate`, `pix_fmt`, `duration`, and audio `sample_rate` / `channels`.

## Production Recipes

### 1. Lossless Trim (Stream Copy) vs Frame-Accurate Cut
```bash
# Fast keyframe-aligned cut (no re-encode)
ffmpeg -ss 00:00:12 -to 00:00:45 -i input.mp4 -c copy cut_fast.mp4

# Frame-accurate cut (re-encode)
ffmpeg -i input.mp4 -ss 00:00:12.250 -to 00:00:45.500 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart cut_exact.mp4
```

### 2. Image Sequence (PNG/EXR) to Master MP4
```bash
ffmpeg -framerate 30 -i frames/frame_%05d.png -i audio.wav \
  -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 256k -shortest -movflags +faststart master.mp4
```

### 3. Transparent Motion Graphics Overlay (ProRes 4444 / WebM VP9 Alpha)
```bash
# Export transparent ProRes 4444 for Premiere/Resolve/FCP
ffmpeg -framerate 30 -i overlay_%05d.png -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le overlay_alpha.mov

# Composite transparent overlay onto base footage
ffmpeg -i base.mp4 -i overlay_alpha.mov -filter_complex "[0:v][1:v]overlay=0:0:shortest=1" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy output.mp4
```

### 4. Audio Loudness Mastering (YouTube -14 LUFS / Podcast & Social -16 LUFS)
```bash
# Single-pass loudnorm (fast)
ffmpeg -i input.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:a aac -b:a 192k normalized.mp4

# Voice ducking (sidechaincompress: duck music [1:a] when voice [0:a] speaks)
ffmpeg -i voice.wav -i music.wav -filter_complex \
  "[1:a]volume=0.35[bg];[bg][0:a]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[ducked];[0:a][ducked]amix=inputs=2:duration=first:dropout_transition=2[out]" \
  -map "[out]" mixed.wav
```

### 5. Vertical Reframe (16:9 to 9:16 Center Crop)
```bash
ffmpeg -i horizontal.mp4 -vf "scale=-2:1920,crop=1080:1920" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart vertical.mp4
```

### 6. Visual Verification Contact Sheet (Deliver-and-Verify Loop)
```bash
# Extract 12 evenly spaced thumbnails into a 4x3 grid for visual QA
ffmpeg -i master.mp4 -vf "fps=12/$(ffprobe -v error -show_entries format=duration -of csv=p=0 master.mp4),scale=480:-1,tile=4x3" -frames:v 1 contact_sheet.png
```

## Non-Negotiable Quality Rules
- Always include `-pix_fmt yuv420p` for H.264 deliverables so QuickTime, Safari, iOS, and social platforms decode cleanly.
- Always include `-movflags +faststart` for web/social MP4 playback.
- Never upscale low-res footage silently without checking aspect ratio (`scale=w:h:force_original_aspect_ratio=decrease,pad=...`).
- Verify every render with `ffprobe` + contact sheet frame inspection before declaring done.
