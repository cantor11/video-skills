# Catálogo de producción de vídeo

[Inicio](README.md) · [Motores y comandos](engine.md) · [Mantenimiento](AGENTS.md)

Empieza por la tarea actual. Abre de dos a cinco guías por etapa cuando haga falta combinar especialidades. En el inventario, el nombre de cada paquete abre su guía o la carpeta que agrupa sus módulos. El manifiesto conserva las revisiones exactas de las fuentes.

## Matriz de decisión

| Objetivo | Empieza por | Complementa con |
|---|---|---|
| Convertir una idea en un plan de rodaje | technical-director-prompt, video-shotcraft | cinematography, production-design-direction, performance-direction |
| Preparar un reel o anuncio | short-form-video-script, viral-hooks-100 | ad-and-ugc-scripts, stop-slop |
| Hacer un tutorial de YouTube | technical-video-script, youtube-scriptwriting | youtube-thumbnail, recordly |
| Producir una serie o documental | openmontage, asset-continuity-management | media-provenance-rights, openverse-core-reference |
| Animar una interfaz | remotion-official, stitch-remotion | remotion-video-toolkit, animation-craft |
| Animar HTML en plano secuencia | hyperframes, onetake | gsap-skills, motionmaxxing, lemo-opuscar |
| Diseñar gráficos editoriales o al ritmo de la música | editorial-motion-graphics, iart-motion-skills | audio-reactive-video-composition, barty-motion-graphics |
| Construir una escena o personaje | blender-skills, threejs-skills-cloudai | threejs-core-reference, 2d-character-rig-animation, manim-skills |
| Integrar imágenes reales y efectos | neural-reality-capture, virtual-production-icvfx | vfx-compositing, color-grading-finishing |
| Revisar un flujo generativo | comfyui-media-workflows | motionclone, asset-continuity-management |
| Editar una entrevista o un pódcast | ghost-editor, auto-editor | claude-shorts, faster-whisper, ffmpeg-core-reference |
| Analizar material de referencia autorizado | rea-video, video-qa-and-review | yt-dlp, ffmpeg-skill-kajisho5 |
| Reparar voz o preparar un doblaje | dialogue-editing-adr, localization-dubbing-production | qwen3-tts, omnivoice, captions-media-accessibility |
| Preparar música, efectos y mezcla | music-supervision-scoring, sound-design-foley | real-sfx, earshot, audio-mixing-mastering |
| Validar una entrega | video-qa-and-review, media-qc-delivery | captions-media-accessibility, media-provenance-rights |
| Buscar y revisar nuevas guías | find-skills, skillspector | awesome-claude-video-skills |

## Flujos de trabajo

1. **Cortometraje**. Cierra guion y storyboard con `short-drama-storyboard`. Usa `production-design-direction` y `performance-direction` para definir decorados, vestuario y actuaciones. Registra continuidad antes de producir los planos. Revisa composición, color y sonido sobre el montaje.
2. **Pieza editorial**. Define el estilo, elige Remotion o HyperFrames y construye un fragmento representativo. Revisa tipografía y movimiento con `impeccable` y `animation-craft`. Integra los efectos, exporta y reproduce el resultado.
3. **Vídeo multilingüe**. Transcribe la versión cerrada, adapta las frases, graba las voces autorizadas y revisa la sincronía por idioma. Genera subtítulos a partir del audio correspondiente y verifica el paquete de entrega.
4. **Referencia a montaje**. Analiza una referencia autorizada con `rea-video`, documenta el ritmo y los planos y diseña una pieza propia. Comprueba los derechos de los recursos y compara el resultado con el guion técnico.
5. **Animación generativa**. Inspecciona el grafo de ComfyUI, registra modelos y versiones, renderiza una muestra y valida continuidad. Compón el plano con VFX y coteja la entrega con sus sumas de verificación.

## Inventario

Los dictámenes corresponden a las 16 incorporaciones de esta revisión. Consulta el [alcance de la revisión](engine.md) antes de ejecutar herramientas. La etiqueta «guía propia» indica que la implementación externa queda en su fuente original.


### 01 · Motores y orquestación

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [OpenMontage](skills/01-video-engines-and-orchestration/openmontage/SKILL.md) | `end-to-end-video-orchestrator` | 1 | Organizar el guion, la búsqueda de recursos y el montaje de producciones por etapas. | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage/tree/cdf36a075870201b164c1d865c00dbf7243c9ac0) (guía propia) |
| [HyperFrames](skills/01-video-engines-and-orchestration/hyperframes/) | `html-gsap-deterministic-engine` | 9 | Componer HTML, CSS, SVG y GSAP con una línea de tiempo reproducible y exportar con HyperFrames. | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/e632441f460f36461756c177456c9fe513f0783e) |
| [Remotion (guía de estudio)](skills/01-video-engines-and-orchestration/remotion-official/SKILL.md) | `remotion-react-engine` | 1 | Preparar secuencias React, subtítulos y renders locales con Remotion. Incluye una guía de estudio y acceso a la fuente oficial. | [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/2d814248b8204fd4ee081ec67a8d334f020a3b88) (guía propia) |
| [Stitch to Remotion (Google Labs)](skills/01-video-engines-and-orchestration/stitch-remotion/SKILL.md) | `ui-design-to-remotion` | 1 | Convertir pantallas y proyectos de Stitch en recorridos animados con Remotion. | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills/tree/5f0a59a4b58fd4e1eac60b95447bfb8005412902) |
| [Remotion Video Toolkit](skills/01-video-engines-and-orchestration/remotion-video-toolkit/SKILL.md) | `remotion-effects-transitions` | 1 | Calcular solapes, máscaras y transiciones entre escenas de Remotion. | [shreefentsar/remotion-video-toolkit](https://github.com/shreefentsar/remotion-video-toolkit/tree/81a412e7872f21f4989e4c07f48cc5b494c294a9) (guía propia) |
| [MotionClone](skills/01-video-engines-and-orchestration/motionclone/SKILL.md) | `generative-motion-cloning` | 1 | Transferir el movimiento de una cámara u objeto a una secuencia generada en GPU. | [LPengYang/MotionClone](https://github.com/LPengYang/MotionClone/tree/8b3d937f005a90c2950c2ec96332fa5c34190c70) (guía propia) |
| [Awesome Claude Video Skills](skills/01-video-engines-and-orchestration/awesome-claude-video-skills/SKILL.md) | `curated-video-skills-index` | 1 | Comparar proyectos de vídeo por categoría y consultar las pruebas del índice externo. | [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills/tree/6ba18e924a9a53afe04e1bf4e3a717500d5b0ede) |
| [ComfyUI](skills/01-video-engines-and-orchestration/comfyui-media-workflows/SKILL.md) | `comfyui-graph-preflight` | 1 | Inspeccionar el grafo, las clases de nodos y las dependencias de modelos antes de ejecutar un flujo local. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 02 · Gráficos en movimiento y edición editorial

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [Editorial Motion Graphics Suite](skills/02-motion-graphics-and-editorial/editorial-motion-graphics/) | `editorial-vox-motion` | 20 | Animar recortes de prensa, titulares, citas y terminales con una estética editorial. | [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills/tree/229022ebca76972e119e36ada23a1648d51665ab), [Liamrjohnston/remotion-motion-graphics-skill](https://github.com/Liamrjohnston/remotion-motion-graphics-skill/tree/b860c7921f2220b9e2a84e815ba0ae7b10858f08), [Cele-san/vox-style-animation](https://github.com/Cele-san/vox-style-animation/tree/598760469edb55686208310652767a61d09f9793) |
| [iArt Motion Skills (Core + 18 Specialized Packs)](skills/02-motion-graphics-and-editorial/iart-motion-skills/) | `modular-motion-library` | 53 | Animar mapas, datos, rótulos, ilustraciones y anuncios. Revisar el resultado con las utilidades de verificación. | [iart-ai · fuentes](manifest/skills-manifest.json) |
| [Barty Motion Graphics](skills/02-motion-graphics-and-editorial/barty-motion-graphics/) | `talking-head-broll-motion` | 6 | Separar sujetos e integrar planos de apoyo animados en vídeos a cámara. | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics/tree/3d83d987d658601d8a1269eb691622bdcd427335) |
| [MotionMaxxing](skills/02-motion-graphics-and-editorial/motionmaxxing/SKILL.md) | `motion-anti-slop-polish` | 1 | Afinar la dirección de arte, el ritmo, la composición y la mezcla de una pieza animada. | [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing/tree/8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c) |
| [OneTake](skills/02-motion-graphics-and-editorial/onetake/SKILL.md) | `continuous-camera-motion` | 1 | Conectar escenas en un plano secuencia con una trayectoria continua de cámara. | [feitangyuan/onetake](https://github.com/feitangyuan/onetake/tree/10ca725efa17697e31fd48394df0921b18509d97) (guía propia) |
| [Lemo-Opuscar](skills/02-motion-graphics-and-editorial/lemo-opuscar/SKILL.md) | `coded-film-styles-catalog` | 1 | Elegir una dirección de arte con pruebas de estilo y consultar el índice externo de referencias. | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar/tree/439b98af08b04400f8fd8a8dd19cd773c0c96532) (guía propia) |
| [Animación reactiva al audio](skills/02-motion-graphics-and-editorial/audio-reactive-video-composition/SKILL.md) | `audio-feature-driven-motion` | 1 | Vincular bandas, pulsos y envolventes a parámetros visuales con muestreo estable por fotograma. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 03 · Montaje, subtítulos, color y entrega

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [FFmpeg Skill (kajisho5)](skills/03-video-editing-and-shorts/ffmpeg-skill-kajisho5/SKILL.md) | `ffmpeg-local-editor` | 1 | Pedir cortes, transiciones, ajuste de encuadre y conversión de formatos a la CLI ffmpeg-skill. | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/0fb5316d31e568f06b5c96856d1f892d503e3449) |
| [FFmpeg Core Reference](skills/03-video-editing-and-shorts/ffmpeg-core-reference/SKILL.md) | `ffmpeg-filtergraph-reference` | 1 | Construir filtros, componer con transparencia, medir sonoridad y generar hojas de contacto con FFmpeg. | Estudio |
| [Ghost Editor](skills/03-video-editing-and-shorts/ghost-editor/SKILL.md) | `talking-head-auto-editor` | 1 | Seleccionar tomas, recortar pausas y reencuadrar una intervención a cámara para un reel vertical. | [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor/tree/daff16f62155f4d21877700dcc69c5b0bfb5a48f) (guía propia) |
| [Auto-Editor Suite](skills/03-video-editing-and-shorts/auto-editor/) | `silence-cut-nle-export` | 3 | Transcribir y exportar cortes y transiciones a editores como Premiere, DaVinci o Final Cut. | [wyattblue/auto-editor](https://github.com/wyattblue/auto-editor/tree/5473abee04c3531df751cb6b9c37820baf803171) |
| [Claude Shorts](skills/03-video-editing-and-shorts/claude-shorts/SKILL.md) | `longform-to-shorts-clipper` | 1 | Localizar fragmentos de un pódcast o vídeo largo y adaptarlos a formato vertical. | [agricidaniel/claude-shorts](https://github.com/agricidaniel/claude-shorts/tree/a369fad9d84287edbb8fa3ab515f268e770f683b) |
| [Rea-Video (VIDEO.md Reverse Engineering)](skills/03-video-editing-and-shorts/rea-video/SKILL.md) | `video-reverse-engineering` | 1 | Desglosar una referencia autorizada plano por plano y documentarla en `VIDEO.md`. | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video/tree/ca688a72c921df6c8f0a9bcf2b6016641b468df3) |
| [Video QA & Review Suite](skills/03-video-editing-and-shorts/video-qa-and-review/) | `multimodal-video-qa` | 2 | Comparar el montaje con el guion técnico y localizar problemas de imagen, ritmo y sonido. | [coreyhaines31/makerskills](https://github.com/coreyhaines31/makerskills/tree/d1ca17e61d017b2c68570e7b5261546efcda88d2), [ncklrs/startup-os-skills](https://github.com/ncklrs/startup-os-skills/tree/916259640e86c4cdb64e69a2aee35e78a638a487) (guía propia) |
| [Color Grading & Finishing](skills/03-video-editing-and-shorts/color-grading-finishing/SKILL.md) | `color-grading-finishing` | 1 | Ajustar el balance tonal y el color, aplicar LUT y revisar el acabado de imagen. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) |
| [Composición VFX](skills/03-video-editing-and-shorts/vfx-compositing/SKILL.md) | `live-action-vfx-compositing` | 1 | Integrar capas, máscaras y fondos con seguimiento de cámara, bordes y grano coherentes. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Control de entrega](skills/03-video-editing-and-shorts/media-qc-delivery/SKILL.md) | `delivery-package-integrity` | 1 | Verificar los archivos entregables, sus sumas SHA-256 y las variantes por destino. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Subtítulos accesibles](skills/03-video-editing-and-shorts/captions-media-accessibility/SKILL.md) | `accessible-timed-text` | 1 | Revisar SRT y WebVTT, identificar hablantes y sonidos, y comprobar solapes y velocidad de lectura. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 04 · Animación, 3D y captura

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [GSAP Official Skills](skills/04-3d-web-animation-and-capture/gsap-skills/) | `gsap-timeline-animation` | 8 | Construir y optimizar líneas de tiempo en GSAP con SVG, Canvas y React. | [greensock/gsap-skills](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760) |
| [Three.js Video Determinism Reference](skills/04-3d-web-animation-and-capture/threejs-core-reference/SKILL.md) | `threejs-video-determinism` | 1 | Reproducir el mismo cuadro en Three.js mediante un reloj controlado, semillas y gestión de recursos de GPU. | Estudio |
| [Three.js Modular Skills (CloudAI-X)](skills/04-3d-web-animation-and-capture/threejs-skills-cloudai/) | `threejs-r3f-engineering` | 18 | Aplicar materiales, iluminación, física, sombreadores y posprocesado con Three.js y React Three Fiber. | [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills/tree/9dd1234d3a3bbc23be6d0d46bce63c2962b940c6) |
| [Blender 3D Suite](skills/04-3d-web-animation-and-capture/blender-skills/) | `blender-3d-pipeline` | 4 | Modelar, aplicar materiales, animar y exportar GLB o FBX en Blender. | [roble3/cc-blender-skill](https://github.com/roble3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af) |
| [Manim CE & Composer](skills/04-3d-web-animation-and-capture/manim-skills/) | `manim-math-animation` | 2 | Animar fórmulas, algoritmos y diagramas técnicos en Manim Community. | [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill/tree/cef045011722d285692e3381d12d4d637da56e18) |
| [Playwright CLI](skills/04-3d-web-animation-and-capture/playwright-cli/SKILL.md) | `browser-capture-automation` | 1 | Capturar una aplicación web, recorrer sus estados y verificar el resultado visual. | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli/tree/e21cc1fbaaff0f57dedc4e1a07f174978f729403) |
| [Pillow Video Imaging](skills/04-3d-web-animation-and-capture/pillow-imaging/SKILL.md) | `python-2d-overlay-imaging` | 1 | Generar rótulos RGBA, miniaturas y capas transparentes con Pillow para FFmpeg. | Estudio |
| [Recordly](skills/04-3d-web-animation-and-capture/recordly/SKILL.md) | `screen-demo-recording` | 1 | Grabar una demostración con acercamientos automáticos y suavizado de cursor. | [webadderallorg/Recordly](https://github.com/webadderallorg/Recordly/tree/58d2c41f4d81f92faafc3941391da384d2bd9f9d) (guía propia) |
| [Rig de personajes 2D](skills/04-3d-web-animation-and-capture/2d-character-rig-animation/SKILL.md) | `puppet-rig-animation` | 1 | Preparar articulaciones, pivotes, deformaciones y poses para animación de marionetas. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Captura de escenas reales](skills/04-3d-web-animation-and-capture/neural-reality-capture/SKILL.md) | `real-scene-reconstruction` | 1 | Planificar cobertura, calibración y reconstrucción por fotogrametría, NeRF o Gaussian splatting. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Producción virtual](skills/04-3d-web-animation-and-capture/virtual-production-icvfx/SKILL.md) | `in-camera-virtual-production` | 1 | Preparar tracking de cámara, sincronización y pruebas de rodaje en escenarios LED. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 05 · Audio, voz y recursos

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [yt-dlp Media Ingestion](skills/05-audio-sfx-transcription-and-media/yt-dlp/SKILL.md) | `media-url-ingestion` | 1 | Descargar fuentes autorizadas, audio, subtítulos o segmentos por tiempo. | [lwmxiaobei/yt-dlp-skill](https://github.com/lwmxiaobei/yt-dlp-skill/tree/7ea92082e15ea19dc3f82e7fa24e155ebe4f44d3) (guía propia) |
| [Faster-Whisper Transcription](skills/05-audio-sfx-transcription-and-media/faster-whisper/SKILL.md) | `local-word-level-transcription` | 1 | Transcribir localmente y obtener marcas por palabra y detección de actividad vocal. | [theplasmak/faster-whisper](https://github.com/theplasmak/faster-whisper/tree/1c8d6a682c56813a540640babe49d9b270ea708c) (guía propia) |
| [Qwen3-TTS (Local GPU Acted Voice)](skills/05-audio-sfx-transcription-and-media/qwen3-tts/SKILL.md) | `local-gpu-acted-tts` | 1 | Dirigir una narración expresiva con instrucciones de interpretación y síntesis local. | Estudio |
| [OmniVoice (Zero-Shot Voice Cloning)](skills/05-audio-sfx-transcription-and-media/omnivoice/SKILL.md) | `local-gpu-voice-cloning` | 1 | Crear una voz de referencia autorizada y comprobar pronunciación y continuidad. | [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice/tree/e3c7218c3b4ed7271d712a47f88085bda802bada) (guía propia) |
| [Earshot (Procedural SFX & Audio QA)](skills/05-audio-sfx-transcription-and-media/earshot/SKILL.md) | `procedural-sfx-and-audio-audit` | 1 | Sintetizar efectos por código y revisar picos, sonoridad y sincronía. | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot/tree/613c86743cc912c1dbbbf7a8c54ac472184b5b05) |
| [Real SFX (Frame-Synced Ducking)](skills/05-audio-sfx-transcription-and-media/real-sfx/SKILL.md) | `frame-synced-sfx-ducking` | 1 | Sincronizar grabaciones propias al cuadro y atenuar efectos bajo la voz. | [Clipwing/skills](https://github.com/Clipwing/skills/tree/edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e) (guía propia) |
| [Sound Design & Foley Architecture](skills/05-audio-sfx-transcription-and-media/sound-design-foley/SKILL.md) | `cinematic-sound-design` | 1 | Diseñar ambientes, perspectiva y capas de sonido para una escena. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) |
| [Openverse SFX & CC Audio](skills/05-audio-sfx-transcription-and-media/openverse-sfx/SKILL.md) | `cc-audio-sfx-search` | 1 | Buscar efectos y música con licencia abierta, sincronizar pulsos y registrar créditos. | [Varnan-Tech/opendirectory](https://github.com/Varnan-Tech/opendirectory/tree/caac7cda5621e289591e4e74b400e66ac72ad25b) |
| [Openverse Editorial Image API Reference](skills/05-audio-sfx-transcription-and-media/openverse-core-reference/SKILL.md) | `cc-editorial-image-search` | 1 | Consultar Openverse para encontrar fotografías, texturas e ilustraciones y verificar su licencia. | Estudio |
| [Localización y doblaje](skills/05-audio-sfx-transcription-and-media/localization-dubbing-production/SKILL.md) | `multilingual-dubbing` | 1 | Adaptar diálogos a otra región con glosario, duración por frase, consentimiento y control de sincronía. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Mezcla y masterización](skills/05-audio-sfx-transcription-and-media/audio-mixing-mastering/SKILL.md) | `multitrack-audio-mastering` | 1 | Mezclar pistas por buses, medir LUFS y pico real, y validar los másteres por destino. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `CAUTION` |
| [Edición de diálogo y ADR](skills/05-audio-sfx-transcription-and-media/dialogue-editing-adr/SKILL.md) | `dialogue-repair-adr` | 1 | Reparar tomas, igualar ambientes, planificar regrabaciones y empatar la perspectiva acústica. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Supervisión musical](skills/05-audio-sfx-transcription-and-media/music-supervision-scoring/SKILL.md) | `music-cue-planning` | 1 | Diseñar el mapa de entradas musicales, las versiones de la banda sonora y las entregas de pistas. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 06 · Descubrimiento y seguridad

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [Find Skills (skills.sh)](skills/06-discovery-and-meta-skills/find-skills/SKILL.md) | `skill-ecosystem-discovery` | 1 | Buscar habilidades en skills.sh y contrastarlas con sus repositorios de origen. | [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/cf40f6eb937e8ec9212250622e95d59b276f6802) |
| [NVIDIA SkillSpector (skill-inspector)](skills/06-discovery-and-meta-skills/skillspector/SKILL.md) | `pre-install-skill-security-audit` | 1 | Inspeccionar el código y los permisos de una skill externa antes de incorporarla. | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector/tree/c41a67a6e4a1832d0af964e4880f3f930863f602) |

### 07 · Calidad, continuidad y contexto

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [Superpowers](skills/07-quality-tokens-memory-and-anti-slop/superpowers/) | `agentic-engineering-workflow` | 14 | Planificar, depurar, probar y verificar cambios en el código de producción. | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) |
| [Stop-Slop](skills/07-quality-tokens-memory-and-anti-slop/stop-slop/SKILL.md) | `prose-anti-slop` | 1 | Eliminar repeticiones y frases vacías de guiones, locuciones y subtítulos. | [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop/tree/8da1f030185bdfe8471220585162991eaeb970e9) |
| [Impeccable](skills/07-quality-tokens-memory-and-anti-slop/impeccable/SKILL.md) | `visual-ui-craft-audit` | 1 | Revisar jerarquía visual, tipografía y composición de las interfaces en pantalla. | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a) |
| [Animation Craft Suite (5 Skills)](skills/07-quality-tokens-memory-and-anti-slop/animation-craft/) | `motion-physics-and-easing` | 5 | Elegir curvas de movimiento y afinar resortes, gestos y transiciones. | Estudio |
| [Awesome Design MD](skills/07-quality-tokens-memory-and-anti-slop/awesome-design-md/SKILL.md) | `brand-design-systems` | 1 | Consultar sistemas de diseño por marca con un índice de estilos local. | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md/tree/990a5dcc995de6690a4af28ad65c2cad0b2eb475) |
| [Modern Web Guidance (Google Chrome)](skills/07-quality-tokens-memory-and-anti-slop/modern-web-guidance/SKILL.md) | `modern-web-apis-css` | 1 | Consultar las API de HTML, CSS y Canvas antes de componer escenas web. | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/f86bda736bdb4cf7391e097b74adb0c2c8b700d0) |
| [Headroom](skills/07-quality-tokens-memory-and-anti-slop/headroom/SKILL.md) | `llm-payload-compression` | 1 | Reducir el volumen de registros y transcripciones antes de enviarlos al modelo. | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom/tree/3249bb0de80f23eec91e6c68a50ac537c7b05844) |
| [Caveman](skills/07-quality-tokens-memory-and-anti-slop/caveman/) | `output-token-compression` | 3 | Resumir respuestas técnicas bajo petición expresa. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7) |
| [Context-Mode](skills/07-quality-tokens-memory-and-anti-slop/context-mode/SKILL.md) | `context-window-sandboxing` | 1 | Consultar por fragmentos los registros de FFmpeg y Remotion. | [mksglu/context-mode](https://github.com/mksglu/context-mode/tree/8733ce4b1bdbecb422049979792a51c7014f6b23) (guía propia) |
| [Claude-Mem](skills/07-quality-tokens-memory-and-anti-slop/claude-mem/) | `cross-session-memory` | 4 | Recuperar decisiones de producción y guías de marca entre sesiones autorizadas. | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/2e51b0982c1a35dd88d893613eb753c6bd0b9820) |
| [Watermarks Remover (AI Metadata Hygiene)](skills/07-quality-tokens-memory-and-anti-slop/watermarks-remover/) | `metadata-and-text-hygiene` | 2 | Revisar caracteres invisibles y metadatos en material propio con autorización, conservando la atribución exigida. | [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover/tree/1f8e0f807369e5a988a92ebc3aa5f0b21cfb083a) |
| [Continuidad entre planos](skills/07-quality-tokens-memory-and-anti-slop/asset-continuity-management/SKILL.md) | `shot-asset-versioning` | 1 | Mantener versiones aprobadas, relaciones entre recursos y continuidad visual entre secuencias. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Procedencia de materiales](skills/07-quality-tokens-memory-and-anti-slop/media-provenance-rights/SKILL.md) | `media-source-clearance` | 1 | Documentar autoría, licencias, consentimientos, territorios y restricciones de cada recurso. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |

### 08 · Guion y dirección

| Paquete | Capacidad | Guías | Cuándo usarlo | Fuente |
|---|---|---:|---|---|
| [Technical Director Prompt Compiler](skills/08-scriptwriting-hooks-and-storytelling/technical-director-prompt/SKILL.md) | `idea-to-technical-director-spec` | 1 | Convertir una idea en una ficha de dirección con poses, cámara, voz, efectos y controles de calidad. | Estudio |
| [Short-Form Video Script (WATCH)](skills/08-scriptwriting-hooks-and-storytelling/short-form-video-script/SKILL.md) | `short-form-watch-script` | 1 | Escribir un guion vertical breve con gancho, desarrollo visual y cierre en bucle. | [social-media-skills/skills](https://github.com/social-media-skills/skills/tree/f28cef2b7067ec64e79c9d85421c022c06659e03) |
| [Viral Hooks 100](skills/08-scriptwriting-hooks-and-storytelling/viral-hooks-100/SKILL.md) | `viral-hook-formulas` | 1 | Proponer aperturas alternativas y comparar qué expectativa crea cada una. | [rediumvex/viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill/tree/e26b339ccf452abf43bb97df54603e4781ae0a8e) |
| [YouTube Scriptwriting (Long-Form)](skills/08-scriptwriting-hooks-and-storytelling/youtube-scriptwriting/SKILL.md) | `longform-youtube-script` | 1 | Estructurar vídeos largos con apertura en frío y transiciones entre capítulos. | [cdeistopened/skill-stack](https://github.com/cdeistopened/skill-stack/tree/d607d66198b250b12c8e05c6d265ddb73d871aa5) |
| [Technical Video Script](skills/08-scriptwriting-hooks-and-storytelling/technical-video-script/SKILL.md) | `technical-devrel-script` | 1 | Preparar demostraciones, tutoriales de código y explicaciones de arquitectura. | [samber/developer-relations-skills](https://github.com/samber/developer-relations-skills/tree/2b1c9c90204bf3feafff44060962861984aa8a9a) |
| [Ad & UGC Scripts Suite](skills/08-scriptwriting-hooks-and-storytelling/ad-and-ugc-scripts/) | `commercial-ugc-ad-scripts` | 3 | Redactar guiones para anuncios, preparar el encargo creativo y comparar ganchos. | [mbfinotti/advertising-skills](https://github.com/mbfinotti/advertising-skills/tree/ab1eb51a249978c9b7bd24b3d589c713a6198fd3) |
| [Short Drama Storyboard](skills/08-scriptwriting-hooks-and-storytelling/short-drama-storyboard/SKILL.md) | `narrative-drama-storyboard` | 1 | Planificar escenas, giros y finales en suspenso para ficción breve. | [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills/tree/590755059d9d0d32c05a06effdabe6a25adc5869) |
| [Video Shotcraft](skills/08-scriptwriting-hooks-and-storytelling/video-shotcraft/SKILL.md) | `shot-composition-grammar` | 1 | Diseñar el encuadre, el eje de cámara y las transiciones entre planos. | [vincentwei1021/video-shotcraft](https://github.com/vincentwei1021/video-shotcraft/tree/ab34074c46f78e9bce3ea8455203d5c684f136eb) |
| [Cinematography](skills/08-scriptwriting-hooks-and-storytelling/cinematography/SKILL.md) | `lighting-lenses-cinematography` | 1 | Elegir distancias focales, iluminación y movimientos de cámara. | [fal-ai-community/skills](https://github.com/fal-ai-community/skills/tree/d002845b98ab6c19757cab9d73f5865407baa940) |
| [YouTube Thumbnail](skills/08-scriptwriting-hooks-and-storytelling/youtube-thumbnail/SKILL.md) | `high-ctr-thumbnail-design` | 1 | Diseñar miniaturas con una jerarquía legible en pantallas pequeñas. | [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills/tree/0e2146f658ba863cf5fab6c63b106cdec17d405a) |
| [Dirección de actores](skills/08-scriptwriting-hooks-and-storytelling/performance-direction/SKILL.md) | `actor-performance-direction` | 1 | Definir objetivos, subtexto, gestos y variaciones interpretativas de cada toma. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
| [Diseño de producción](skills/08-scriptwriting-hooks-and-storytelling/production-design-direction/SKILL.md) | `set-props-wardrobe` | 1 | Coordinar escenografía, utilería, vestuario y paleta por lugar y época. | [calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1) · `APPROVE` |
