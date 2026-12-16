---
name: technical-director-prompt
description: Transforms any raw creative video idea into a rigorous 9-part Technical Video Production & Direction Spec (rendering pipeline, polygon/texture/shader constraints, camera shot list, lighting design, per-sentence pose choreography, emotional voice acting direction, Foley cue sheet, and anti-slop prohibitions). Use BEFORE building any custom 3D, PS1/retro, horror, narrative, or stylized video project.
---

# Technical Video Director & Prompt Compiler

Converts a loose creative idea into an unambiguous **Technical Production Brief** so coding agents, 3D renderers, voice engines, and audio pipelines execute with studio-director precision instead of generic defaults.

## When to Activate
- Whenever the user gives a raw concept, genre, aesthetic, or visual constraint (e.g., "PS1 horror low-poly raccoon in a cell", "editorial Vox explainer", "cyberpunk product teaser") and expects high technical fidelity.
- Always run right after or alongside Category 08 scriptwriting (`short-form-video-script`, `viral-hooks-100`, `stop-slop`) and BEFORE writing 3D/Remotion/HyperFrames code.

## Mandatory 9-Section Output Schema

Every compiled direction brief MUST define all 9 sections concretely (no vague adjectives like "cinematic" or "cool" without exact numbers/parameters):

### 1. Visual World & Render Pipeline Contract
- Target aesthetic & era references (e.g., PS1 Silent Hill / Puppet Combo / Optimum Tech).
- Exact output resolution & aspect ratio (e.g., `1080x1920` 9:16 30fps) AND native internal render resolution if retro/low-res (e.g., `270x480` upscaled 4x integer nearest-neighbor, `antialias: false`, `image-rendering: pixelated`).
- Geometry budget & shading (`flatShading: true`, approximate triangle budget per hero subject, e.g., ~300 tris).
- Texture pipeline (resolution e.g., `64x64` procedural code-painted pixel canvases, `NearestFilter`, `generateMipmaps = false`).
- Mandatory shaders & post-processing (e.g., PS1 GTE clip-space vertex grid snapping, 15-bit RGB555 4x4 Bayer ordered color dithering, subtle vignette/bloom).
- Locked color palette (max 3-4 intentional hex values + lighting color temperatures in Kelvin).

### 2. Anti-Slop Prohibition List
- Explicitly ban the top 5 generic AI tropes for this genre (e.g., smooth Phong shading, bilinear texture blur, neon cyan/purple glows, flat corporate TTS, bordered caption boxes).

### 3. Subject Rig & Per-Sentence Pose Table
- List every articulated joint/bone of the hero subject (`pelvis`, `torso`, `head`, `jaw`, `armL/R`, `forearmL/R`, `tail`, `ears`).
- Map **1 distinct named pose per sentence** with exact body posture, head tilt/gaze, hand placement, and subtle idle micro-motion (tremor, breathing, twitch).

### 4. Environment & Practical Lighting Spec
- Define physical enclosure geometry, key props, and **motivated practical light sources** (e.g., swinging flickering overhead cage bulb, cold moonlit barred slit, distant hallway spill) with exact shadow contrast and fog density.

### 5. Retention Script (First-Person / Narrative Hook)
- 0-2s scroll-stopping hook + open loop (incognita).
- Crisp, active-voice human lines passing `stop-slop` (zero filler, concrete sensory details).
- Escalating tension -> chilling twist or decisive payoff.

### 6. Shot List & Camera Grammar (Sentence-by-Sentence Table)
For every sentence:
| Sentence # | Shot Type | Focal Length / FOV | Angle / Dutch Roll | Movement | Lighting Cue | Character Pose |
|---|---|---|---|---|---|---|

### 7. Expressive Voice Acting & Spatial Acoustic Direction
- Voice engine choice (prefer local expressive GPU TTS like `Qwen3-TTS-12Hz-1.7B-VoiceDesign` or `OmniVoice` voice cloning over flat cloud TTS).
- Per-sentence acting `instruct` (emotion, whisper vs tension, pace, pauses).
- Post-processing spatial chain (cell/room convolution reverb, proximity EQ, era-accurate bitrate/tape grit).

### 8. Sound Design & Foley Cue Sheet
- Continuous room tone / atmospheric bed (e.g., damp bunker hum, distant water drips).
- Exact frame/beat triggers for Foley (chains, iron bars, bulb buzz/flicker, wood/metal impacts) and dramatic silence drops (cutting bed right before the final reveal!).

### 9. Deliver-and-Verify QA Gate
- Render stills across every distinct shot/pose + visually audit against Section 1 & Section 2 constraints.
- Watch and listen to the final rendered `.mp4` directly via multimodal review (`video-qa-and-review`) and report real findings.
