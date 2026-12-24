# MASTER SKILLS ROUTER — AI Video Creation Skills Suite (`skills.MD`)

Este documento es el **indice maestro y enrutador operativo** para agentes de IA (Antigravity, Claude Code, Codex, Cursor, OpenCode, Gemini CLI) dentro de `video-skills`.

Antes de usar las skills por primera vez, ejecuta `python scripts/setup.py` (o `.\scripts\setup.ps1` / `./scripts/setup.sh`) para materializar `skills/` de forma idempotente desde `manifest/skills-manifest.json`. Para mantener o evolucionar el catalogo, sigue estrictamente [`AGENTS.md`](./AGENTS.md).

---

## 1. Protocolo Operativo del Agente (Reglas Obligatorias)

1. **Carga bajo demanda (Token Discipline)**: Nunca cargues todos los `SKILL.md` a la vez. Lee esta tabla primero, selecciona solo las **2 a 5 skills exactas** requeridas para la fase actual y lee unicamente esos archivos.
2. **Pre-produccion y Direccion antes de animar**:
   - Ante una idea cruda: compila primero un brief tecnico (`08.../technical-director-prompt`) o guion de alta retencion (`08.../short-form-video-script` + `08.../viral-hooks-100` para vertical; `08.../youtube-scriptwriting` o `08.../technical-video-script` para formato largo/tecnico) y limpia el texto con `07.../stop-slop`.
   - Inspecciona todo media existente con `ffprobe` antes de cortar, transcodificar o componer.
3. **Bucle Deliver-and-Verify (Prohibido entregar a ciegas)**:
   - Verifica visualmente fotogramas clave (`npx remotion still`, contact sheets en `02.../iart-motion-skills/_core/tools/verify/`) y revisa el MP4 final con `03.../video-qa-and-review`.
   - Audita niveles de audio, sincronia de subtitulos/SFX y LUFS (`-14` YouTube / `-16` Social) antes de dar por cerrado el export.
4. **Higiene Anti-Slop obligatoria**:
   - Guiones, hooks y captions: `07.../stop-slop`.
   - UI, tipografia y composicion visual: `07.../impeccable` + `02.../motionmaxxing`.
   - Curvas de movimiento y fisica: `07.../animation-craft`.
5. **Proteccion de contexto y seguridad**:
   - Logs extensos (>20 lineas): usa `07.../context-mode` o `07.../headroom`.
   - Sesiones largas multi-escena: usa `07.../caveman` y `07.../claude-mem`.
   - Antes de instalar cualquier skill externa nueva: auditala con `06.../skillspector`.

---

## 2. Matriz de Decision Rapida (Objetivo -> Skills a Cargar)

| Objetivo | Skill Principal | Skills de Apoyo |
|---|---|---|
| **Idea cruda -> Guion de comedia/sitcom viral (setup, escalada, callback, remate)** | `08.../screenwriting-comedy-drama` + `08.../short-form-video-script` + `08.../viral-hooks-100` | `08.../short-drama-storyboard`, `07.../stop-slop` |
| **Idea cruda -> Especificacion tecnica de direccion (3D, shaders, poses, camara, luz, voz)** | `08.../technical-director-prompt` + `08.../procedural-short-film-directing` + `08.../video-shotcraft` + `08.../cinematography` | `08.../short-drama-storyboard`, `07.../stop-slop` |
| **Idea cruda -> Guion vertical viral (Reels, TikTok, Shorts)** | `08.../short-form-video-script` + `08.../viral-hooks-100` | `08.../ad-and-ugc-scripts`, `07.../stop-slop` |
| **Guion largo YouTube o tutorial tecnico + Thumbnail alto CTR** | `08.../youtube-scriptwriting` + `08.../technical-video-script` + `08.../youtube-thumbnail` | `08.../viral-hooks-100`, `07.../stop-slop` |
| **Produccion end-to-end multi-etapa (documental, explainer, montaje)** | `01.../openmontage` | `08.../short-form-video-script`, `05.../openverse-sfx`, `05.../earshot` |
| **Motion graphics en HTML/CSS/GSAP o plano secuencia continuo (99 estilos)** | `01.../hyperframes` + `02.../onetake` + `02.../lemo-opuscar` | `02.../motionmaxxing`, `04.../gsap-skills`, `07.../impeccable` |
| **Video programatico en React/TS (Remotion, Stitch UI, datos, captions)** | `01.../remotion-official` + `01.../stitch-remotion` + `01.../remotion-video-toolkit` | `05.../real-sfx`, `07.../animation-craft` |
| **Editorial Motion Graphics / Estilo Vox / Paper Collage / Documental** | `02.../editorial-motion-graphics` + `02.../gbro-collage-broll` | `02.../iart-motion-skills`, `05.../openverse-core-reference`, `02.../motionmaxxing` |
| **Motion graphics especializados (Ads, Charts, Maps, Lower Thirds, TikTok, WebGL)** | `02.../iart-motion-skills` + `02.../barty-motion-graphics` | `04.../manim-skills`, `07.../animation-craft` |
| **Talking-head crudo -> Reel editado / Corte automatico de silencios + Export NLE** | `03.../ghost-editor` + `03.../auto-editor` | `05.../faster-whisper`, `03.../ffmpeg-skill-kajisho5`, `03.../color-grading-finishing` |
| **Video largo / Podcast -> Shorts verticales** | `03.../claude-shorts` | `05.../yt-dlp`, `05.../faster-whisper`, `01.../remotion-official` |
| **Edicion directa con FFmpeg y Color Grading / Finishing** | `03.../ffmpeg-skill-kajisho5` + `03.../ffmpeg-core-reference` + `03.../color-grading-finishing` | `05.../real-sfx` |
| **Ingenieria inversa de cualquier video de referencia (`VIDEO.md` + remake)** | `03.../rea-video` | `01.../hyperframes`, `05.../yt-dlp`, `05.../faster-whisper` |
| **QA multimodal post-render (ver, escuchar y criticar MP4 final)** | `03.../video-qa-and-review` | `05.../earshot`, `07.../impeccable` |
| **Cortometraje 3D estilo Roblox autentico ("En mi pueblo" / R6-R15 / Luau / decals)** | `04.../roblox-style-video` + `04.../roblox-reels-skill` + `04.../claude-animation-skills` + `04.../roblox-ai-skills` | `08.../screenwriting-comedy-drama`, `08.../procedural-short-film-directing`, `05.../qwen3-tts` |
| **Reels estilizados virales (PS2, Sims, Zach D Films, Minecraft, Kurzgesagt, Diorama, p5.brush)** | `04.../claude-animation-skills` + `04.../roblox-video-style` + `04.../claude-animation-base` | `04.../threejs-awesome-graphics`, `08.../retention-audit` |
| **Auditoria de retencion, drop-off y click-triangle (titulo/portada/Frame 1)** | `08.../retention-audit` | `08.../viral-hooks-100`, `03.../video-qa-and-review` |
| **Escenas 3D (Three.js, Blender QA pipeline) y animacion matematica (Manim)** | `04.../threejs-core-reference` + `04.../threejs-skills-cloudai` + `04.../threejs-awesome-graphics` + `04.../blender-skills` + `04.../blender-short-film-pipeline` + `04.../manim-skills` | `02.../iart-motion-skills`, `04.../playwright-cli` |
| **Clonar movimiento de camara/objeto por difusion local GPU** | `01.../motionclone` | `03.../ffmpeg-core-reference` |
| **Capturar demos de software, web apps o generar overlays RGBA en Python** | `04.../recordly` + `04.../playwright-cli` + `04.../pillow-imaging` | `07.../impeccable`, `08.../youtube-thumbnail` |
| **Voz actuada local GPU, clonacion vocal, SFX, Foley y mezcla al frame** | `05.../qwen3-tts` + `05.../omnivoice` + `05.../real-sfx` + `05.../earshot` + `05.../sound-design-foley` | `05.../openverse-sfx`, `05.../faster-whisper` |
| **Descubrir y auditar seguridad de nuevas skills antes de instalar** | `06.../find-skills` + `06.../skillspector` | `01.../awesome-claude-video-skills`, `07.../superpowers` |

---

## 3. Catalogo Maestro Deduplicado (1 Capacidad Unica por Paquete)

### 01. Motores de Video y Orquestacion (`skills/01-video-engines-and-orchestration/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **OpenMontage** | `end-to-end-video-orchestrator` | `OpenMontageInc/OpenMontage` | `skills/01-video-engines-and-orchestration/openmontage/SKILL.md` | Producciones completas multi-etapa (12 pipelines YAML, rutas zero-key, notas de produccion). |
| **HyperFrames** | `html-gsap-deterministic-engine` | `heygen-com/hyperframes` | `skills/01-video-engines-and-orchestration/hyperframes/skills/*/SKILL.md` | Motor HTML/CSS/SVG/GSAP determinista (`seek(t)`) con 9 skills (incluye `reverse-any-video` y `style-sampling`). |
| **Remotion Official Skills** | `remotion-react-engine` | `remotion-dev/skills` | `skills/01-video-engines-and-orchestration/remotion-official/skills/*/SKILL.md` | Base oficial React/TypeScript a MP4 (captions, render, markup, multimedia, elements, studio). |
| **Stitch to Remotion** | `ui-design-to-remotion` | `google-labs-code/stitch-skills` | `skills/01-video-engines-and-orchestration/stitch-remotion/remotion/SKILL.md` | Convertir pantallas UI / proyectos Stitch en videos walkthrough animados en Remotion. |
| **Remotion Video Toolkit** | `remotion-effects-transitions` | `shreefentsar/remotion-video-toolkit` | `skills/01-video-engines-and-orchestration/remotion-video-toolkit/SKILL.md` | Recetas de VFX, compositing y transiciones avanzadas dentro de Remotion. |
| **MotionClone** | `generative-motion-cloning` | `LPengYang/MotionClone` | `skills/01-video-engines-and-orchestration/motionclone/SKILL.md` | Transferencia generativa de movimiento de camara/objeto desde video referencia con GPU CUDA. |
| **Awesome Claude Video Skills** | `curated-video-skills-index` | `zhuyansen/awesome-claude-video-skills` | `skills/01-video-engines-and-orchestration/awesome-claude-video-skills/SKILL.md` | Indice local auditado (`SAFE`) y benchmarks de 560+ repositorios de skills de video. |

---

### 02. Motion Graphics y Editorial (`skills/02-motion-graphics-and-editorial/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **Editorial Motion Graphics** | `editorial-vox-motion` | `charlie947/motion-graphics-skills`, `Liamrjohnston/remotion-motion-graphics-skill`, `Cele-san/vox-style-animation` | `skills/02-motion-graphics-and-editorial/editorial-motion-graphics/*/skills/*/SKILL.md` | Estetica editorial ("printed, not lit"), estilo Vox, recortes de articulos, terminales y briefs de launch films. |
| **iArt Motion Skills (18 Packs + Verify)** | `modular-motion-library` | `iart-ai/motion-skills` + 18 packs `iart-ai/*` | `skills/02-motion-graphics-and-editorial/iart-motion-skills/*/skills/*/SKILL.md` | Biblioteca modular (ads, b-roll, charts, maps, kinetic type, lower thirds, TikTok, WebGL) + scripts `verify/` (`contact-sheet.sh`, `probe-mp4.sh`). |
| **Barty Motion Graphics** | `talking-head-broll-motion` | `Barty-Bart/motion-graphics` | `skills/02-motion-graphics-and-editorial/barty-motion-graphics/skills/*/SKILL.md` | B-roll animado sobre talking-head, separacion de sujetos y 3 niveles de energia para explainers. |
| **MotionMaxxing** | `motion-anti-slop-polish` | `Tejashmakwana/motionmaxxing` | `skills/02-motion-graphics-and-editorial/motionmaxxing/SKILL.md` | Direccion de arte y pulido para transformar motion graphics con aspecto AI slop en piezas de estudio. |
| **OneTake** | `continuous-camera-motion` | `feitangyuan/onetake` | `skills/02-motion-graphics-and-editorial/onetake/SKILL.md` | Peliculas de motion graphics en plano secuencia continuo sin cortes bruscos tipo diapositiva. |
| **Lemo-Opuscar (99 Film Styles)** | `coded-film-styles-catalog` | `lemomo-ai/lemo-opuscar` | `skills/02-motion-graphics-and-editorial/lemo-opuscar/*/SKILL.md` | Seleccion de 99 estilos cinematograficos ejecutables en codigo (paletas, tipografia, camara, ritmo). |
| **gbro Collage B-roll** | `halftone-collage-broll-assembly` | `pyang5166/gbro-collage-broll` | `skills/02-motion-graphics-and-editorial/gbro-collage-broll/SKILL.md` | B-roll vertical editorial en papel collage halftone ensamblado desde vacio con aprobacion en 3 compuertas (metafora -> imagen fija/still -> Gemini Omni Flash + QA). Veredicto seguridad: `CAUTION` acotado (requiere `GEMINI_API_KEY` y confirmacion explicita antes de generar). |

---

### 03. Edicion de Video, FFmpeg, Color y QA (`skills/03-video-editing-and-shorts/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **FFmpeg Skill (kajisho5)** | `ffmpeg-local-editor` | `kajisho5/ffmpeg-skill` | `skills/03-video-editing-and-shorts/ffmpeg-skill-kajisho5/SKILL.md` | Editor local estructurado con 42 herramientas tipadas de FFmpeg y servidor MCP (cortes, captions, reframe, loudness). |
| **FFmpeg Core Reference** | `ffmpeg-filtergraph-reference` | Studio reference (`FFmpeg/FFmpeg`) | `skills/03-video-editing-and-shorts/ffmpeg-core-reference/SKILL.md` | Recetas CLI de bajo nivel: `filter_complex`, ProRes 4444 alpha, sidechain ducking, `loudnorm` y contact sheets. |
| **Ghost Editor** | `talking-head-auto-editor` | `kurbaitaev/ghost-editor` | `skills/03-video-editing-and-shorts/ghost-editor/SKILL.md` | Transformar grabaciones crudas hablando a camara en Reels terminados con 19 estilos y perfiles `taste.json`. |
| **Auto-Editor Suite** | `silence-cut-nle-export` | `wyattblue/auto-editor` | `skills/03-video-editing-and-shorts/auto-editor/*/SKILL.md` | Eliminacion automatica de silencios/pausas muertas, transiciones y exportacion XML a Premiere/DaVinci/FCP. |
| **Claude Shorts** | `longform-to-shorts-clipper` | `agricidaniel/claude-shorts` | `skills/03-video-editing-and-shorts/claude-shorts/SKILL.md` | Extraccion de clips verticales virales desde videos largos/podcasts con puntuacion IA y seguimiento de cursor. |
| **Rea-Video** | `video-reverse-engineering` | `JuneYaooo/rea-video` | `skills/03-video-editing-and-shorts/rea-video/skills/rea-video/SKILL.md` | Ingenieria inversa toma por toma de cualquier video a `VIDEO.md` + `report.html` (real vs AI vs codigo + plan de remake). |
| **Video QA & Review Suite** | `multimodal-video-qa` | `coreyhaines31/makerskills` (`watch-video`), `ncklrs/startup-os-skills` (`remotion-video-reviewer`) | `skills/03-video-editing-and-shorts/video-qa-and-review/*/*/SKILL.md` | Auditoria multimodal obligatoria post-render sobre MP4 y composiciones Remotion antes de entregar. |
| **Color Grading & Finishing** | `color-grading-finishing` | `calesthio/generative-media-skills` | `skills/03-video-editing-and-shorts/color-grading-finishing/color-grading-finishing/SKILL.md` | Correccion de color, LUTs, balance tonal, grano filmico y acabado cinematografico final. |

---

### 04. 3D, Animacion Web, Manim y Captura (`skills/04-3d-web-animation-and-capture/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **GSAP Official Skills** | `gsap-timeline-animation` | `greensock/gsap-skills` | `skills/04-3d-web-animation-and-capture/gsap-skills/skills/*/SKILL.md` | Timelines GSAP, plugins, ScrollTrigger, React y optimizacion dentro de HyperFrames o HTML/SVG/Canvas. |
| **Three.js Video Determinism** | `threejs-video-determinism` | Studio reference (`mrdoob/three.js`) | `skills/04-3d-web-animation-and-capture/threejs-core-reference/SKILL.md` | Reglas de determinismo de cuadro (`seek(t)`, PRNG con semilla, sRGB/tone mapping, disposal GPU) para video 3D. |
| **Three.js Modular Skills** | `threejs-r3f-engineering` | `cloudai-x/threejs-skills` | `skills/04-3d-web-animation-and-capture/threejs-skills-cloudai/skills/*/SKILL.md` | 13 skills modulares de Three.js y React Three Fiber (geometria, materiales, shaders, luces, postproceso). |
| **Blender 3D Suite** | `blender-3d-pipeline` | `roble3/cc-blender-skill` | `skills/04-3d-web-animation-and-capture/blender-skills/*/SKILL.md` | Modelado, materiales, animacion y exportacion GLB/FBX en Blender via Python (`bpy`). |
| **Manim CE & Composer** | `manim-math-animation` | `adithya-s-k/manim_skill` | `skills/04-3d-web-animation-and-capture/manim-skills/*/SKILL.md` | Animaciones matematicas, algoritmos y diagramas tecnicos estilo 3Blue1Brown en Manim CE. |
| **Playwright CLI** | `browser-capture-automation` | `microsoft/playwright-cli` | `skills/04-3d-web-animation-and-capture/playwright-cli/playwright-cli/SKILL.md` | Captura determinista headless de web apps, frames HTML/WebGL y verificacion visual. |
| **Pillow Video Imaging** | `python-2d-overlay-imaging` | Studio reference (`python-pillow/Pillow`) | `skills/04-3d-web-animation-and-capture/pillow-imaging/SKILL.md` | Lower thirds RGBA, miniaturas, compositing alfa, super-sampling LANCZOS y pipe `rawvideo` a FFmpeg. |
| **Recordly** | `screen-demo-recording` | `webadderallorg/Recordly` | `skills/04-3d-web-animation-and-capture/recordly/SKILL.md` | Grabacion de pantalla y demos de producto con zooms automaticos y suavizado de cursor. |
| **Claude Animation Base** | `hand-painted-p5-cartoon-animation` | `JohnHeibel/ClaudeAnimationBase` | `skills/04-3d-web-animation-and-capture/claude-animation-base/SKILL.md` | Kit de animacion 2D pintada a mano en `p5.js` + `p5.brush`: tinta vibrante (`BOIL`), acuarela, 5 vistas clave, 31 emociones actuadas y render MP4 headless en Chrome. |
| **Muse Stylized Pack (Diorama & Hidup)** | `stylized-diorama-and-hidup-worlds` | `bungrahman/muse-video-skills` | `skills/04-3d-web-animation-and-capture/roblox-video-style/*/SKILL.md` | Stickman, storybook 2D plano, dioramas en miniatura y reglas de entorno vivo (`hidup_video`). |
| **Roblox Style Video (R6/R15 Autentico)** | `roblox-r6-r15-authentic-video` | `yuzhang-zhong/roblox-style-video` | `skills/04-3d-web-animation-and-capture/roblox-style-video/skills/roblox-style-video/SKILL.md` | ADN visual autentico Roblox Studio: torso `2x2x1` + extremidades `1x2x1` al ras, cabeza barrel `SpecialMesh` (`1.2x1.2x1.2`), `SmoothPlastic` micro-biselado, 41 decals 2D clasicos con lip-sync, 55 temas de cast, `BillboardGui`, exportacion `.luau` y 13 compuertas anti-drift. |
| **Roblox Reels Skill (In This Town)** | `in-this-town-remotion-reels` | `playlikemen/roblox-reels-skill` | `skills/04-3d-web-animation-and-capture/roblox-reels-skill/skills/*/SKILL.md` | Reels verticales `"In this town"` / cartoon 3D en Three.js + Remotion: reloj anclado a palabra (`W(line, word)`), ritmo de cortes 1-2 s, stickers comicos, captions en zona segura Shorts y estribillo callback. |
| **Claude Animation Skills (16 Packs)** | `viral-stylized-reel-packs` | `artemnovitckii/claude-animation-skills` | `skills/04-3d-web-animation-and-capture/claude-animation-skills/skills/*/SKILL.md` | 16 plantillas virales en Three.js/HTML sin metraje (`roblox` con plasticos redondeados/punos acampanados/shatter 6 bloques, `ps2`, `sims`, `zach-d-films`, `minecraft`, `low-poly`, `kurzgesagt`, `vox`, etc.). |
| **Roblox Studio AI Skills** | `roblox-studio-cutscenes-vfx` | `SyphoDev-yt/roblox-ai-skills` | `skills/04-3d-web-animation-and-capture/roblox-ai-skills/*/SKILL.md` | Especificaciones JSON headless de animacion R6/R15 en Blender, cutscenes, VFX, mapas, modelos 3D, texturas y SFX. Veredicto seguridad: `CAUTION` (subida privada opcional requiere `ROBLOX_API_KEY` y consentimiento). |
| **Three.js Awesome Graphics** | `threejs-advanced-graphics-lighting` | `scottstts/Threejs-Awesome-Graphics-Agent-Skills` | `skills/04-3d-web-animation-and-capture/threejs-awesome-graphics/*/SKILL.md` | Animacion procedural avanzada en Three.js, direccion de camara, GI/iluminacion, sombras, exposicion/color grading, arquitectura procedural, VFX y validacion visual. |
| **Blender Short-Film QA Pipeline** | `blender-short-film-qa-pipeline` | `remi-kailli/blender-procedural-animation-skill` | `skills/04-3d-web-animation-and-capture/blender-short-film-pipeline/*/SKILL.md` | Direccion de cortometrajes 3D en Blender con Python: poses doradas, 12 principios de actuacion corporal, auditoria de manos/contactos y revision de calidad independiente. |

---

### 05. Audio, Voz Local GPU, SFX y Media Libre (`skills/05-audio-sfx-transcription-and-media/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **yt-dlp Media Ingestion** | `media-url-ingestion` | `lwmxiaobei/yt-dlp-skill` + hub | `skills/05-audio-sfx-transcription-and-media/yt-dlp/SKILL.md` | Descarga de referencias, pistas WAV, subtitulos SRT y segmentos por rango desde YouTube y 1000+ sitios. |
| **Faster-Whisper** | `local-word-level-transcription` | `theplasmak/faster-whisper` + hub | `skills/05-audio-sfx-transcription-and-media/faster-whisper/SKILL.md` | Transcripcion local 4x mas rapida (CTranslate2) con `word_timestamps=True` y Silero VAD para captions exactos. |
| **Qwen3-TTS (GPU Acted Voice)** | `local-gpu-acted-tts` | Studio skill (`QwenLM/Qwen3-TTS`) | `skills/05-audio-sfx-transcription-and-media/qwen3-tts/SKILL.md` | **Motor por defecto para voz expresiva en espanol/ingles** sin tono robotico (`Qwen3-TTS-12Hz-1.7B-VoiceDesign` local CUDA en toma continua). |
| **OmniVoice (Voice Cloning)** | `local-gpu-voice-cloning` | `k2-fsa/OmniVoice` + hub | `skills/05-audio-sfx-transcription-and-media/omnivoice/SKILL.md` | Clonacion de voz zero-shot en 600+ idiomas a 40x tiempo real en GPU local a partir de un clip de 3-10 s. |
| **Earshot** | `procedural-sfx-and-audio-audit` | `Leonxlnx/earshot` | `skills/05-audio-sfx-transcription-and-media/earshot/skills/*/SKILL.md` | Sintesis procedural de SFX/foley por codigo en CPU local y auditoria acustica (LUFS, picos, sincronia). |
| **Real SFX** | `frame-synced-sfx-ducking` | `Clipwing/skills` | `skills/05-audio-sfx-transcription-and-media/real-sfx/skills/*/SKILL.md` | Deteccion de cues visuales, 78 sonidos CC0 integrados, sincronia al cuadro, ducking bajo voz y puente a After Effects. |
| **Sound Design & Foley** | `cinematic-sound-design` | `calesthio/generative-media-skills` | `skills/05-audio-sfx-transcription-and-media/sound-design-foley/sound-design-foley/SKILL.md` | Arquitectura de capas sonoras cinematograficas (room tone, foley diegetico, perspectiva espacial, risers y mezcla). |
| **Openverse SFX** | `cc-audio-sfx-search` | `Varnan-Tech/opendirectory` | `skills/05-audio-sfx-transcription-and-media/openverse-sfx/openverse-sfx/SKILL.md` | Busqueda sin API key de SFX/musica Creative Commons, beat-matching (`librosa`), -16 LUFS y `credits.txt`. |
| **Openverse Image API** | `cc-editorial-image-search` | Studio reference (`WordPress/openverse`) | `skills/05-audio-sfx-transcription-and-media/openverse-core-reference/SKILL.md` | Consulta REST directa de fotografias, texturas e ilustraciones editoriales CC0/CC-BY con licencia verificada. |

---

### 06. Descubrimiento y Seguridad de Skills (`skills/06-discovery-and-meta-skills/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **Find Skills** | `skill-ecosystem-discovery` | `vercel-labs/skills` | `skills/06-discovery-and-meta-skills/find-skills/find-skills/SKILL.md` | Descubrir nuevas skills en `skills.sh` y GitHub cuando existe una brecha real de capacidad. |
| **NVIDIA SkillSpector** | `pre-install-skill-security-audit` | `NVIDIA/SkillSpector` | `skills/06-discovery-and-meta-skills/skillspector/skills/skill-inspector/SKILL.md` | **Obligatorio antes de instalar** cualquier skill externa: 71 reglas en 17 categorias (prompt injection, exfiltracion, OSV.dev, YARA, MCP) + veredicto `APPROVE`/`CAUTION`/`REJECT`. |

---

### 07. Calidad, Tokens, Memoria y Anti-Slop (`skills/07-quality-tokens-memory-and-anti-slop/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **Superpowers (15 skills)** | `agentic-engineering-workflow` | `obra/superpowers` | `skills/07-quality-tokens-memory-and-anti-slop/superpowers/skills/*/SKILL.md` | Brainstorming, planes atomicos, TDD, depuracion sistematica, subagentes paralelos y verificacion con evidencia. |
| **Stop-Slop** | `prose-anti-slop` | `hardikpandya/stop-slop` | `skills/07-quality-tokens-memory-and-anti-slop/stop-slop/SKILL.md` | Eliminar patrones y muletillas de escritura IA en guiones, locuciones, titulos y subtitulos. |
| **Impeccable** | `visual-ui-craft-audit` | `pbakaus/impeccable` | `skills/07-quality-tokens-memory-and-anti-slop/impeccable/*/SKILL.md` | Auditoria visual anti-slop (`craft-floor`), jerarquia tipografica y pulido de UI/tarjetas en video. |
| **Animation Craft (5 skills)** | `motion-physics-and-easing` | Studio curated pack | `skills/07-quality-tokens-memory-and-anti-slop/animation-craft/*/SKILL.md` | Fisica de resortes, vocabulario de motion, curvas de easing y micro-pulido estilo Apple/Emil Kowalski. |
| **Awesome Design MD** | `brand-design-systems` | `VoltAgent/awesome-design-md` | `skills/07-quality-tokens-memory-and-anti-slop/awesome-design-md/SKILL.md` | 84 sistemas visuales `DESIGN.md` (Apple, Linear, Stripe, Vercel, Raycast) para direccion artistica consistente. |
| **Modern Web Guidance** | `modern-web-apis-css` | `GoogleChrome/modern-web-guidance` | `skills/07-quality-tokens-memory-and-anti-slop/modern-web-guidance/modern-web-guidance/SKILL.md` | APIs modernas de HTML/CSS/Canvas/View Transitions antes de maquetar escenas web/HyperFrames. |
| **Headroom** | `llm-payload-compression` | `headroomlabs-ai/headroom` | `skills/07-quality-tokens-memory-and-anti-slop/headroom/headroom/SKILL.md` | Comprimir JSON de `ffprobe`, logs pesados y transcripciones antes de enviarlos al LLM sin perder errores. |
| **Caveman** | `output-token-compression` | `JuliusBrussee/caveman` | `skills/07-quality-tokens-memory-and-anti-slop/caveman/skills/*/SKILL.md` | Ahorro de ~65% de tokens de salida en sesiones largas o iteraciones multi-escena. |
| **Context-Mode** | `context-window-sandboxing` | `mksglu/context-mode` | `skills/07-quality-tokens-memory-and-anti-slop/context-mode/skills/*/SKILL.md` | Sandbox SQLite FTS5 para mantener logs extensos de FFmpeg/Remotion fuera del contexto activo. |
| **Claude-Mem** | `cross-session-memory` | `thedotmack/claude-mem` | `skills/07-quality-tokens-memory-and-anti-slop/claude-mem/plugin/skills/*/SKILL.md` | Memoria persistente entre sesiones para series recurrentes, guias de marca, fuentes y decisiones de pipeline. |
| **Watermarks Remover** | `metadata-and-text-hygiene` | `guillaumemeyer/watermarks-remover` | `skills/07-quality-tokens-memory-and-anti-slop/watermarks-remover/skills/*/SKILL.md` | Limpieza de Unicode invisible y metadatos residuales C2PA/EXIF/XMP en archivos propios antes de publicar. |

---

### 08. Guion, Direccion Cinematografica, Hooks y Storyboard (`skills/08-scriptwriting-hooks-and-storytelling/`)

| Paquete | Capacidad Unica (`capability_id`) | Origen | Ruta Local | Cuando usar |
|---|---|---|---|---|
| **Technical Director Prompt** | `idea-to-technical-director-spec` | Studio skill | `skills/08-scriptwriting-hooks-and-storytelling/technical-director-prompt/SKILL.md` | Compila cualquier idea cruda en un brief tecnico de 9 secciones (render, shaders, poses por frase, camara, voz, Foley, QA). |
| **Short-Form Video Script (WATCH)** | `short-form-watch-script` | `social-media-skills/skills` | `skills/08-scriptwriting-hooks-and-storytelling/short-form-video-script/short-form-video-script/SKILL.md` | Metodo WATCH para Reels/TikTok/Shorts (15-60 s): gancho 0-3 s, open loops, doble pista muda+audio y cierre en loop. |
| **Viral Hooks 100** | `viral-hook-formulas` | `rediumvex/viral-hooks-skill` | `skills/08-scriptwriting-hooks-and-storytelling/viral-hooks-100/SKILL.md` | 100 formulas psicologicas de apertura en 10 disparadores para generar 3 opciones A/B/C (<12 palabras). |
| **YouTube Scriptwriting** | `longform-youtube-script` | `cdeistopened/skill-stack` | `skills/08-scriptwriting-hooks-and-storytelling/youtube-scriptwriting/youtube-scriptwriting/SKILL.md` | Guionizacion horizontal larga (>2 min) con apertura en frio 0-30 s, re-hooks de capitulo y retencion sostenida. |
| **Technical Video Script** | `technical-devrel-script` | `samber/developer-relations-skills` | `skills/08-scriptwriting-hooks-and-storytelling/technical-video-script/technical-video-script/SKILL.md` | Guiones para demos tecnicas, tutoriales de codigo, hardware/setups y arquitectura sin relleno ni perdida de rigor. |
| **Ad & UGC Scripts Suite** | `commercial-ugc-ad-scripts` | `mbfinotti/advertising-skills` | `skills/08-scriptwriting-hooks-and-storytelling/ad-and-ugc-scripts/*/SKILL.md` | Guiones UGC de alta conversion, briefs creativos y analisis de hooks para anuncios verticales. |
| **Short Drama Storyboard** | `narrative-drama-storyboard` | `zenstory-ai/drama-skills` | `skills/08-scriptwriting-hooks-and-storytelling/short-drama-storyboard/short-drama-storyboard/SKILL.md` | Storyboard escena por escena para terror corto, suspenso y ficcion narrativa con giros y cliffhangers. |
| **Video Shotcraft** | `shot-composition-grammar` | `vincentwei1021/video-shotcraft` | `skills/08-scriptwriting-hooks-and-storytelling/video-shotcraft/SKILL.md` | Gramatica de planos, ejes de camara, transiciones y composicion cinematografica para video en codigo o IA. |
| **Cinematography** | `lighting-lenses-cinematography` | `fal-ai-community/skills` | `skills/08-scriptwriting-hooks-and-storytelling/cinematography/cinematography/SKILL.md` | Direccion de fotografia: distancias focales, esquemas de iluminacion dramatica y movimientos de camara. |
| **YouTube Thumbnail** | `high-ctr-thumbnail-design` | `charlie947/social-media-skills` | `skills/08-scriptwriting-hooks-and-storytelling/youtube-thumbnail/youtube-thumbnail/SKILL.md` | Composicion y jerarquia visual de portadas/miniaturas de alto CTR legibles en movil. |
| **Screenwriting & Sitcom Comedy** | `sitcom-comedy-and-dramaturgy` | `jtydhr88/screenwriting-skills` | `skills/08-scriptwriting-hooks-and-storytelling/screenwriting-comedy-drama/*/SKILL.md` | Mecanica de comedia basada en premisa (setup/punchline, toppers, running gags, callbacks, remates), conflicto de personaje, dialogo afilado, giros de escena y anatomia de genero. |
| **Procedural Short-Film Directing** | `procedural-short-film-editing` | `MengTo/Skills` | `skills/08-scriptwriting-hooks-and-storytelling/procedural-short-film-directing/*/SKILL.md` | Direccion y montaje de cortos 3D por codigo: intencion observable de personaje, motivos visuales, transiciones de plano, camara FPV y rigging modular. |
| **Retention Audit & Storytelling Hooks** | `video-retention-dropoff-audit` | `yaxeen/storytelling-skills` | `skills/08-scriptwriting-hooks-and-storytelling/retention-audit/*/SKILL.md` | Auditoria de retencion por zonas, triangulo de clic (portada/titulo/Frame 1), mapeo de caidas a beats y extraccion de picos de repeticion. |

---

## 4. Pipelines Recomendados

### Pipeline 0 — Pre-Produccion Universal (Idea Cruda -> Guion + Direccion Tecnica)
1. `08.../viral-hooks-100` -> 3 ganchos A/B/C (<12 palabras).
2. `08.../short-form-video-script` (vertical) o `08.../youtube-scriptwriting` / `08.../technical-video-script` (largo/tecnico) + `07.../stop-slop`.
3. `08.../technical-director-prompt` + `08.../video-shotcraft` + `08.../cinematography` -> `DIRECTOR_SPEC.md` con presupuesto tecnico, tabla de tomas/poses, iluminacion y cue sheet Foley.

### Pipeline A — 3D Estilizado / Narrativa / Terror en Remotion + Three.js + Voz Local GPU
1. **Pipeline 0** + `08.../short-drama-storyboard`.
2. `05.../qwen3-tts` (toma continua en GPU local para consistencia de hablante) + `05.../faster-whisper` (alineacion por palabra) + `05.../sound-design-foley` / `05.../earshot`.
3. `04.../threejs-core-reference` + `04.../threejs-skills-cloudai` (o `04.../blender-skills`) + `01.../remotion-official`.
4. Render de stills QA + MP4 final -> inspeccion multimodal con `03.../video-qa-and-review`.

### Pipeline B — Editorial / Explainer / Launch Film (HTML/GSAP o Remotion)
1. **Pipeline 0** + `02.../lemo-opuscar` o `07.../awesome-design-md` para fijar direccion visual.
2. `01.../hyperframes` + `04.../gsap-skills` + `02.../onetake` (o `02.../editorial-motion-graphics` + `01.../stitch-remotion`).
3. `02.../motionmaxxing` + `07.../impeccable` + `07.../animation-craft`.
4. `05.../real-sfx` + `05.../openverse-sfx` + `03.../color-grading-finishing` + `03.../video-qa-and-review`.

### Pipeline C — Ingenieria Inversa y Remake de un Video de Referencia
1. `05.../yt-dlp` (si viene de URL) -> `03.../rea-video` (genera `VIDEO.md` + `report.html` + plan de remake).
2. Reconstruir escenas por codigo (`01.../remotion-official` o `01.../hyperframes`) o edicion (`03.../ffmpeg-skill-kajisho5` + `03.../auto-editor`).
3. Verificacion final con `03.../video-qa-and-review` + higiene `07.../watermarks-remover`.
