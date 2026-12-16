---
name: threejs-core-reference
description: Core Three.js (mrdoob/three.js) reference for deterministic 3D video rendering, offscreen frame stepping, camera choreography, and GPU cleanup. Use alongside threejs-skills-cloudai and threejs-skills-impertio.
---

# Three.js Core Reference (`mrdoob/three.js`)

Upstream repository: `https://github.com/mrdoob/three.js`
Official docs: `https://threejs.org/docs/`

## When to Use This Skill
- Building 3D scenes, product turntables, 3D typography, procedural geometry, shaders, or WebGL/WebGPU sequences destined for video rendering (Remotion `@remotion/three`, HyperFrames, or Playwright frame capture).
- For granular topic-specific rules (materials, lighting, shaders, R3F, postprocessing, WebGPU, physics), load the specialized skills in:
  - `../threejs-skills-cloudai/skills/` (13 modular skills)
  - `../threejs-skills-impertio/skills/` (24 deterministic skills)

## Deterministic Video Rendering Rules (Critical)
Real-time `requestAnimationFrame` + `performance.now()` breaks deterministic video exports. When rendering Three.js to MP4:

1. **Drive Everything from Explicit Time `t` or `frame / fps`**:
   - Never rely on `clock.getDelta()` or wall-clock `Date.now()` for animations.
   - Expose a pure `seek(tSeconds)` function (HyperFrames / Playwright capture) or read `useCurrentFrame()` (Remotion `@remotion/three`).
2. **Deterministic Randomness**:
   - Seed all PRNGs (Mulberry32 / splitmix32) for particle systems, noise offsets, and procedural layouts so every frame render is reproducible.
3. **Renderer Setup for Sharp Video Output**:
   - `preserveDrawingBuffer: true` when capturing canvases via `toDataURL()` / `readPixels()`.
   - `antialias: true`, `renderer.outputColorSpace = THREE.SRGBColorSpace`, `renderer.toneMapping = THREE.ACESFilmicToneMapping`, `renderer.toneMappingExposure = 1.0`.
   - Lock `renderer.setPixelRatio(1)` at target canvas resolution (e.g., `1920x1080` or `1080x1920`) so headless render dimensions match exact video pixels.
4. **Cinematic Camera Motion**:
   - Use `THREE.CatmullRomCurve3` for smooth camera paths and eased `lookAt` targets rather than linear interpolation.
   - Prefer 35mm-50mm equivalent FOV (`35`-`45` degrees) over wide default FOV (`75`) to prevent cheap perspective distortion.
5. **Strict GPU Disposal**:
   - Call `.dispose()` on geometries, materials, textures, and render targets on unmount/scene swap to prevent headless Chromium OOM during long video renders.

## Minimal Deterministic Seek Harness
```js
import * as THREE from 'three';

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(1920, 1080, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, 1920 / 1080, 0.1, 100);
camera.position.set(0, 1.5, 5);

window.seek = (t) => {
  // Pure function of t (seconds): update transforms, uniforms, mixers
  // mixer.setTime(t);
  renderer.render(scene, camera);
};
```
