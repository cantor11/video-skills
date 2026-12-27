---
name: claude-animation-base
description: Hand-painted 2D cartoon character animation kit powered by p5.js and p5.brush with boiling ink linework, watercolor fills, 5 drawn key views, 31 acted emotions, and a headless Chrome MP4 renderer. Use when the user asks for hand-drawn, hand-painted, storybook, cartoon, or watercolor 2D character animation rendered deterministically from code.
---

# Claude Animation Base (p5.js + p5.brush)

Wrapper skill for [`JohnHeibel/ClaudeAnimationBase`](https://github.com/JohnHeibel/ClaudeAnimationBase) (MIT).

## Core Principle

Before writing any scene code, read `ANIMATION_GUIDE.md` in this directory and inspect the optional model sheets in the [upstream docs](https://github.com/JohnHeibel/ClaudeAnimationBase/tree/0ac8bf2b31942376cb6b8c4074715595d512acd2/docs):
- `docs/emotions.jpg` (31 acted character emotions)
- `docs/views.jpg` (5 key views: front, 3/4, side, back 3/4, back; motion helpers and hats)

## Key Visual Rules (from `ANIMATION_GUIDE.md`)

1. **Solid 2D painted medium**: Draw everything through `paint()` and `inkLine()` (`p5.brush`). Avoid raw p5 shapes (`rect`, `ellipse`) that look flat/digital.
2. **Boiling linework**: `jit()` and `random()` reseed at 12 fps (`BOIL`) for authentic hand-drawn wobble. Isolate each element with `boilSeed(key)` and use `hash(i)` for stable geometry.
3. **Pure flat 2D (no 3D projection)**: Turn characters through drawn key views (`turn()`, `spinView()`). Use overlap, scale, and atmospheric color for depth.
4. **Show, don't write**: Prefer visual acting and painted emote marks (`!`, `?`, sweat, hearts, bulb) over typed captions or text signs unless explicitly requested.
5. **Beat-synced life & transitions**: Drive motion on `PROJECT.bpm`, transition moods through `emotions()` (anticipation, squint, take, overshoot), and link every shot seam with a transition (`brushWipe`, `iris`, whip pan, match cut).
6. **Audience-paced reads**: Give every key action anticipation, held meaning time, and clean follow-through so first-time viewers follow every beat.

## Local Layout

| Path | Purpose |
|---|---|
| `ANIMATION_GUIDE.md` | Complete rules, storyboarding workflow, and engine API |
| `src/clawd.js` | Character rig: views, emotions, eyes, mouths, hats, emotes, dances |
| `src/core.js` | Brush painting, easing/timing, springs, camera, `glow()`, paper grain |
| `src/timeline.js` | Shot scheduler, standalone loops, brush-wipe transitions |
| `src/config.js` | Duration and BPM configuration |
| `src/scenes/demo.js` | Working 11-second demo scene reference |
| `render.mjs` | Headless Chrome renderer (contact sheets, frame strips, crops, stills, MP4) |
| `studio.html` | Interactive browser scrubber (`?loop=emotions` / `?loop=views`) |
| `gpu_probe.mjs` | WebGL backend probe for headless GPU environments |

## Typical Workflow

Copy the kit files into your active video project directory (do NOT install `node_modules` inside `skills/`):

```bash
npm install --ignore-scripts
# Preview & QA sheets
node render.mjs --sheet=0,1,2,3,4,5 --out=out/check/sheet.jpg
node render.mjs --strip=2.0:2.5 --cols=6 --out=out/check/strip.jpg
# Render final MP4 (requires Chrome/Chromium and ffmpeg)
node render.mjs --clip --out=out/video.mp4
```

### Runtime Notes

- Requires Node.js, Google Chrome/Chromium (`--chrome=<path>` or `CHROME_PATH`), and `ffmpeg`.
- Without a dedicated GPU, `p5.brush` watercolor fills render slowly; use `--soft-gl` for software WebGL or swap heavy watercolor fills for lighter washes.
- On Linux headless GPU hosts, pass `--gpu-angle=vulkan` or `--gpu-angle=gl-egl` after checking with `node gpu_probe.mjs <chrome-path>`.
- Always mux optional audio via `--audio=assets/track.mp3` and verify output with `video-qa-and-review`.
