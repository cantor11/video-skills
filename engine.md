# Motores y herramientas de producción

[Catálogo](skills.MD) · [Inicio](README.md) · [Mantenimiento](AGENTS.md)

Elige el motor a partir del material y del formato final. Abre la guía de la fila elegida. Define resolución, fps, duración, idiomas, canal de entrega y recursos autorizados antes de preparar la línea de tiempo.

| Si partes de… | Guía | Entorno que requiere la producción |
|---|---|---|
| Guion con investigación y varias etapas | [OpenMontage](skills/01-video-engines-and-orchestration/openmontage/SKILL.md) | Motor OpenMontage externo si se automatizan las etapas |
| Interfaces o una composición en React | [Remotion](skills/01-video-engines-and-orchestration/remotion-official/SKILL.md) | Node.js, React y Remotion en el proyecto |
| Escenas HTML, SVG y CSS | [HyperFrames](skills/01-video-engines-and-orchestration/hyperframes/hyperframes/SKILL.md) y [GSAP](skills/04-3d-web-animation-and-capture/gsap-skills/gsap-timeline/SKILL.md) | Node.js, CLI de HyperFrames y navegador compatible |
| Flujo generativo local | [ComfyUI](skills/01-video-engines-and-orchestration/comfyui-media-workflows/SKILL.md) | Para producir, ComfyUI y modelos. Para inspeccionar un JSON basta Python |
| Escena tridimensional | [Three.js](skills/04-3d-web-animation-and-capture/threejs-core-reference/SKILL.md) o [Blender](skills/04-3d-web-animation-and-capture/blender-skills/blender-animation/SKILL.md) | WebGL o Blender con su Python |
| Animación matemática | [Manim](skills/04-3d-web-animation-and-capture/manim-skills/manimce-best-practices/SKILL.md) | Manim Community y LaTeX si hay fórmulas que lo requieren |
| Grabación y pistas de voz | [FFmpeg](skills/03-video-editing-and-shorts/ffmpeg-core-reference/SKILL.md) y [Faster-Whisper](skills/05-audio-sfx-transcription-and-media/faster-whisper/SKILL.md) | FFmpeg, ffprobe y modelo local si se transcribe |
| Narración expresiva o voz autorizada | [Qwen3-TTS](skills/05-audio-sfx-transcription-and-media/qwen3-tts/SKILL.md) u [OmniVoice](skills/05-audio-sfx-transcription-and-media/omnivoice/SKILL.md) | Entorno Python aislado con modelos y aceleración compatibles |

## Del material al máster

1. Mantén fuentes, cachés, secretos y resultados fuera de la biblioteca. Trabaja en una carpeta de producción aparte. Inspecciona el material con `ffprobe -v error -show_streams -show_format -of json entrada.mp4`.
2. Cierra el guion y una muestra con audio. Registra las entradas y salidas en cuadros y comprueba la continuidad de los planos antes de lanzar un render completo.
3. Comprueba inicio, cortes, texto pequeño y último cuadro. Escucha el máster y coteja duración, sincronía y niveles con las especificaciones del destino.
4. Guarda el máster, los subtítulos por idioma, los créditos y un informe de control. La revisión automática complementa la reproducción del archivo final.

## Utilidades incluidas

Desde la raíz del repositorio, sustituye las rutas de ejemplo por archivos locales. Usa Python 3.11 o posterior para estas cuatro utilidades. Las tres primeras leen los archivos indicados. La última llama además al FFmpeg local. La comprobación de un flujo de ComfyUI lee el grafo sin ejecutar nodos.

```sh
python skills/01-video-engines-and-orchestration/comfyui-media-workflows/scripts/inspect_workflow.py workflow_api.json --pretty
python skills/03-video-editing-and-shorts/captions-media-accessibility/scripts/validate_captions.py es.srt --pretty
python skills/03-video-editing-and-shorts/media-qc-delivery/scripts/verify_manifest.py entrega manifest-sha256.txt --require-all-files
python skills/05-audio-sfx-transcription-and-media/audio-mixing-mastering/scripts/measure_loudness.py mezcla.wav --pretty
```

## Alcance y procedencia

La carpeta contiene instrucciones y recursos seleccionados. Las aplicaciones, extensiones, modelos, tipografías, bibliotecas de sonido y medios de demostración se obtienen aparte. Los ejemplos que dependen de la instalación completa de un proveedor se ejecutan en ese entorno. Usa `python scripts/setup.py --only ID --sources` para localizar la revisión. Revisa dependencias y permisos antes de ejecutar código externo.

- **Guías locales con referencia externa**. OpenMontage, MotionClone, Remotion y su toolkit, OneTake, Lemo-Opuscar, Ghost Editor, Recordly, yt-dlp, Faster-Whisper, OmniVoice, Real SFX, Context Mode y la revisión de composiciones Remotion. Para los estilos de OneTake y Lemo-Opuscar consulta las restricciones de uso de sus originales.
- **Adaptaciones**. HyperFrames omite el envío automático de eventos en los auxiliares incluidos. MotionMaxxing consulta la variable explícita de ElevenLabs y omite el generador externo. Las herramientas del sistema pueden tener preferencias de telemetría propias. La guía principal de Ghost Editor cubre montaje local. El módulo Zernio separa la previsualización de la publicación. Claude Shorts conserva las guías y utilidades de corte. El renderizador completo se distribuye aparte.
- **Acceso a datos**. Las guías de análisis multimodal, memoria, transcripción, voz y recursos en línea pueden describir servicios externos. Obtén permiso antes de transferir material, usar cuentas o generar cargos. Conserva licencias, consentimiento de voz y atribuciones.

## Cobertura del clon

El catálogo integra los 90 módulos que antes quedaban solo en la instalación local. Cada uno conserva su nombre y enlaza la revisión de referencia. Se compararon los nombres y textos con las fuentes, se revisaron los permisos y se inspeccionaron estáticamente los recursos seleccionados siguiendo Skill Inspector, sin ejecutar los instaladores ni la CLI de SkillSpector. Los doce paquetes llevan `CAUTION` y un límite específico en `review_note`.

| Paquete | Guías integradas | Alcance y dependencias |
|---|---:|---|
| remotion-official | 14 | Guías de estudio para React y Remotion con ejemplos y enlace a las fuentes de la versión 4.0.550. |
| hyperframes | 1 | `agent-wrapped` monta una retrospectiva con datos agregados aportados por el titular. |
| ffmpeg-skill-kajisho5 | 17 | Procedimientos de desarrollo del propio proyecto. Se conserva la revisión histórica que contiene los módulos de `.claude/skills`. |
| ghost-editor | 1 | `zernio-publish` incluye una preparación local en Python con ffprobe. Comprueba el destino del archivo de previsualización. Solo el envío necesita Zernio. |
| playwright-cli | 1 | `dev` documenta cómo mantener la CLI en su repositorio fuente. |
| earshot | 1 | `real-sound` incluye scripts, plantillas y referencias. Requiere el entorno de audio de Earshot, Python, FFmpeg y Node para el multiplexado. |
| real-sfx | 1 | `hyperframes-to-after-effects` explica cómo reconstruir capas. La automatización opcional requiere la herramienta externa y After Effects. |
| modern-web-guidance | 1 | Guía y referencias de extensiones de Chrome. Prueba los permisos en un perfil separado. |
| superpowers | 1 | `using-superpowers` elige la metodología en función de la tarea. |
| caveman | 19 | Comunicación, desarrollo y medición. Los informes de uso real dependen de los contadores del anfitrión. |
| context-mode | 3 | Diagnóstico, estadísticas y actualización con el servidor MCP de Context Mode. |
| claude-mem | 30 | Memoria, informes y mantenimiento del complemento. Instala el proveedor aparte si necesitas sus consultas. El historial y la configuración permanecen en el equipo. |

De las 90 guías, 61 son selecciones de terceros con ajustes de alcance y atribución. Las otras 29 son versiones de estudio con el mismo nombre. Las 14 de Remotion y la de Clipwing enlazan los originales porque la revisión consultada no incluye una licencia de redistribución clara para esas guías. Las 14 restantes sustituyen flujos con telemetría, lectura de datos, configuración persistente, publicación o instrucciones globales. Las adaptaciones conservan el objetivo y pueden usar pasos manuales en lugar de las automatizaciones del proveedor.

Los 14 módulos adaptados por alcance son `agent-wrapped`, `using-superpowers`, `caveman-compress`, `caveman-setup`, `2026`, `agent-cost-report`, `ccs-align`, `learn-codebase`, `mode-creator`, `owner-goals`, `request-progress`, `screenpipe`, `version-bump`, `wowerpoint`.

Para consultar los auxiliares originales abre el enlace al final de la guía. Si necesitas la implementación del proveedor, trabaja en un directorio externo con la revisión indicada. Evita instalar otra copia en el catálogo. Los ejemplos de mantenimiento se aplican al proyecto de origen. El clonado y la auditoría no ejecutan código de estos módulos.

## Revisión de las 16 incorporaciones

Se seleccionaron guías de [Generative Media Skills](https://github.com/calesthio/generative-media-skills/tree/8c85352d5d75d4dcbe58480bd138e37b9742bab1/skills/production) con licencia MIT. En el [catálogo](skills.MD) aparecen con su dictamen. Se revisaron los textos y las operaciones de los cuatro scripts siguiendo [Skill Inspector](skills/06-discovery-and-meta-skills/skillspector/SKILL.md). Revisión manual sin escaneo de la CLI SkillSpector. El alcance se limita a los archivos incluidos.

- `APPROVE` para las doce guías documentales y los tres validadores locales de grafos, subtítulos e integridad de entregas.
- `CAUTION` para `audio-mixing-mastering`. Su medidor usa un subproceso FFmpeg con argumentos separados y tiempo límite. Usa un binario de confianza y entradas locales autorizadas. El dictamen excluye el binario y los servicios externos.

## Paquetes de animación y guion incorporados en la fusión

Los doce paquetes incluyen 62 guías. El [catálogo](skills.MD) enlaza los módulos y el [manifiesto](manifest/skills-manifest.json) identifica revisiones, licencias y límites. Se revisaron las fuentes manualmente, sin la CLI de SkillSpector. La comprobación del catálogo no ejecuta renderizadores ni servicios externos.

| Trabajo | Paquetes y requisitos |
|---|---|
| Collage editorial | `gbro-collage-broll` requiere aprobación de la metáfora y del cuadro clave. El envío a Gemini requiere autorización para los archivos y el coste. |
| Animación pintada | `claude-animation-base` incluye la guía, los archivos de p5.js y el renderizador. Instala las dependencias en una copia del proyecto. Las hojas de referencia están en el original. |
| Reels y dioramas | `roblox-video-style` reúne cuatro estilos Muse. `claude-animation-skills` contiene dieciséis módulos. Los tipos de letra, GSAP, los modelos de voz y los instaladores se obtienen por separado. |
| Personajes y escenas | `roblox-style-video` incluye el motor local. `roblox-reels-skill` incluye ocho guías y una selección de plantillas y utilidades sin las pistas de audio. `roblox-ai-skills` se limita a la documentación de siete especialidades de [SyphoDev](https://www.youtube.com/@SyphoDev), para distribución gratuita con atribución. Las herramientas de carga y configuración quedan fuera. |
| Cortos 3D | `threejs-awesome-graphics` y `blender-short-film-pipeline` cubren cámara, iluminación y control de poses. Consulta [PS1/PS2](styles/ps1-low-poly-horror.md) cuando corresponda. |
| Guion y montaje | `screenwriting-comedy-drama`, `procedural-short-film-directing` y `retention-audit` conectan los cambios de escena con el arco narrativo y la retención. |

Los comandos de cada fuente que dependan de medios o programas ausentes requieren su entorno original. Consulta `python scripts/setup.py --only ID --sources`. La exportación incluye todas las guías versionadas del paquete seleccionado.
