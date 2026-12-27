---
name: pillow-imaging
description: Python Pillow (python-pillow/Pillow) skill for programmatic video frame generation, thumbnails, lower thirds, alpha compositing, typography overlays, contact sheets, and direct rawvideo piping to FFmpeg.
---

# Pillow Imaging for Video Pipelines (`python-pillow/Pillow`)

Upstream repository: `https://github.com/python-pillow/Pillow`
Install: `pip install Pillow` (or `uv add pillow`)

## When to Use This Skill
- Generating crisp thumbnails, title cards, lower thirds, or transparent RGBA overlay PNGs for video compositing.
- Batch-processing or annotating extracted video frames (crops, borders, drop shadows, halftones, paper grain, cutouts).
- Rendering programmatic 2D frame sequences directly into FFmpeg via stdin pipe without writing intermediate PNGs to disk.
- Building visual QA contact sheets to verify rendered videos.

## Core Video Pipeline Patterns

### 1. Supersampled Crisp Rendering (Anti-Aliased Shapes & Text)
Render at 2x resolution in RGBA and downsample with `Image.Resampling.LANCZOS` for broadcast-clean edges:

```python
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
SCALE = 2
canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
draw = ImageDraw.Draw(canvas)

font = ImageFont.truetype("Inter-Bold.ttf", 72 * SCALE)
draw.rounded_rectangle(
    [80 * SCALE, 860 * SCALE, 820 * SCALE, 990 * SCALE],
    radius=16 * SCALE,
    fill=(18, 18, 22, 230),
)
draw.text((120 * SCALE, 888 * SCALE), "LOWER THIRD TITLE", font=font, fill=(250, 250, 250, 255))

final = canvas.resize((W, H), Image.Resampling.LANCZOS)
final.save("lower_third.png")
```

### 2. Direct Pillow-to-FFmpeg Raw Video Pipe (Zero Temp Files)
```python
import subprocess
from PIL import Image, ImageDraw

W, H, FPS, DURATION = 1920, 1080, 30, 5
cmd = [
    "ffmpeg", "-y",
    "-f", "rawvideo", "-vcodec", "rawvideo",
    "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
    "-i", "-",
    "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
    "output.mp4",
]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for frame_idx in range(FPS * DURATION):
    img = Image.new("RGB", (W, H), (16, 18, 24))
    draw = ImageDraw.Draw(img)
    x = int((frame_idx / (FPS * DURATION)) * (W - 200))
    draw.rectangle([x, 480, x + 200, 600], fill=(245, 196, 81))
    proc.stdin.write(img.tobytes())
proc.stdin.close()
proc.wait()
```

### 3. Safe Alpha Compositing
Always use `Image.alpha_composite(base_rgba, overlay_rgba)` instead of `base.paste(overlay, mask=overlay)` when both layers contain semi-transparent pixels; `.paste()` darkens semi-transparent edges.

## Guardrails
- Always use `Image.Resampling.LANCZOS` (modern Pillow 10+ API; `Image.ANTIALIAS` is removed).
- Use `draw.textbbox((0, 0), text, font=font)` (not removed `draw.textsize`) to measure text dimensions accurately for centering and word-wrapping.
- Convert to `"RGB"` before saving JPEG or piping `rgb24` to FFmpeg.
