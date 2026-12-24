# video-skills — Declarative & Idempotent AI Video Creation Skills Suite

Setup automatizado, limpio e **idempotente** que organiza y sincroniza una coleccion deduplicada de skills para agentes de IA (Antigravity, Claude Code, Codex, OpenCode, Cursor, Gemini CLI) enfocada en produccion de video profesional con IA y codigo: Remotion, HyperFrames, Three.js, Blender, Manim, FFmpeg, voz actuada local en GPU, SFX/Foley, ingenieria inversa (`VIDEO.md`), QA multimodal, guionizacion de alta retencion y auditoria de seguridad.

**Principio de diseno:** este repositorio NO guarda cientos de repositorios clonados ni binarios pesados en Git. Guarda la especificacion declarativa (`manifest/skills-manifest.json`), las skills propias de estudio (`custom-skills/`), el router maestro (`skills.MD`), la guia de mantenimiento autonomo (`AGENTS.md`) y el motor de sincronizacion idempotente (`scripts/setup.py`).

---

## Inicio Rapido (1 Comando, Idempotente)

Requisitos previos: `git` y `python 3.10+` (sin dependencias pip externas).

```powershell
# Windows (PowerShell)
git clone https://github.com/cantor11/video-skills.git
cd video-skills
.\scripts\setup.ps1
python scripts/audit.py
```

```bash
# macOS / Linux
git clone https://github.com/cantor11/video-skills.git
cd video-skills
./scripts/setup.sh
python3 scripts/audit.py
```

Ejecutar `setup` una vez, dos veces o en una maquina limpia converge exactamente al mismo arbol `skills/` (clonado superficial/sparse en paralelo, sin carpetas `.git` anidadas, sin fixtures maliciosos de pruebas, sin videos de demo pesados y con poda automatica de directorios obsoletos).

### Opciones del CLI (`scripts/setup.py`)

```bash
python scripts/setup.py                    # Sincronizacion completa idempotente + poda de obsoletos
python scripts/setup.py --check            # Verificar drift sin modificar archivos (exit 0 si esta al dia)
python scripts/setup.py --only rea-video   # Actualizar un solo paquete por id
python scripts/setup.py --category 08      # Sincronizar una sola categoria (01..08)
python scripts/setup.py --workers 8        # Ajustar concurrencia de clonado paralelo
python scripts/setup.py --target-dir /ruta # Materializar en un directorio alternativo
```

---

## Estructura del Repositorio

```text
video-skills/
├── README.md                          # Guia de uso y arquitectura
├── skills.MD                          # Router maestro para el agente IA (matriz, catalogo y pipelines)
├── AGENTS.md                          # Protocolo autonomo de auditoria, descubrimiento, no-duplicacion y git push
├── manifest/
│   └── skills-manifest.json           # Fuente unica de verdad (1 capability_id unico por paquete)
├── custom-skills/                     # Unicamente skills propias/hubs ligeros sin repo upstream (~128 KB)
├── scripts/
│   ├── setup.py                       # Motor cross-platform idempotente de clonado y sincronizacion
│   ├── setup.ps1                      # Lanzador rapido Windows PowerShell
│   ├── setup.sh                       # Lanzador rapido macOS / Linux
│   └── audit.py                       # Validador de integridad, rutas en skills.MD y cero duplicados
└── skills/                            # (En .gitignore) Arbol generado automaticamente por setup.py
    ├── 01-video-engines-and-orchestration/      # OpenMontage, HyperFrames, Remotion Official, Stitch-Remotion, Toolkit, MotionClone, Awesome Index
    ├── 02-motion-graphics-and-editorial/        # Editorial Vox Suite, iArt (18 packs + verify), Barty, MotionMaxxing, OneTake, Lemo-Opuscar, gbro Collage B-roll
    ├── 03-video-editing-and-shorts/             # FFmpeg (kajisho5 + core), Ghost Editor, Auto-Editor, Claude Shorts, Rea-Video, Video QA, Color Grading
    ├── 04-3d-web-animation-and-capture/         # GSAP, Three.js (determinism + CloudAI-X + Awesome Graphics), Blender 3D + Short-Film QA, Manim CE, Playwright CLI, Pillow, Recordly, Claude Animation Base (p5.brush), Roblox Style Video (R6/R15/Luau), Roblox Reels (In This Town), Claude Animation Skills (16 viral packs), Roblox AI Skills (Cutscenes/VFX), Muse Stylized (Stickman/Diorama/Hidup)
    ├── 05-audio-sfx-transcription-and-media/    # yt-dlp, Faster-Whisper, Qwen3-TTS, OmniVoice, Earshot, Real-SFX, Sound Design, Openverse SFX & Images
    ├── 06-discovery-and-meta-skills/            # Find-Skills (skills.sh), NVIDIA SkillSpector (auditoria de seguridad pre-instalacion)
    ├── 07-quality-tokens-memory-and-anti-slop/  # Superpowers, Stop-Slop, Impeccable, Animation Craft, Awesome Design MD, Modern Web, Headroom, Caveman, Context-Mode, Claude-Mem, Watermarks-Remover
    └── 08-scriptwriting-hooks-and-storytelling/ # Technical Director Prompt, Procedural Short-Film Directing, Screenwriting & Sitcom Comedy, Retention Audit, WATCH Short-Form Script, Viral Hooks 100, YouTube Script, Technical Script, Ad/UGC Scripts, Short Drama Storyboard, Video Shotcraft, Cinematography, YouTube Thumbnail
```

---

## Como lo Usa y Mantiene un Agente IA

1. **Produccion de video**: el agente lee [`skills.MD`](./skills.MD), consulta la Matriz de Decision Rapida y carga solo las 2-5 skills exactas de `skills/` necesarias para la tarea.
2. **Mantenimiento y evolucion autonoma**: el agente sigue [`AGENTS.md`](./AGENTS.md) para:
   - Sincronizar y verificar que las skills actuales sigan vigentes (`setup.py` + `audit.py`).
   - Descubrir nuevas skills actuales (`find-skills` + `awesome-claude-video-skills` + GitHub).
   - Pasar el **Filtro de Seguridad (`NVIDIA SkillSpector`)** y el **Filtro Estricto de No-Duplicacion** (prohibido agregar skills redundantes; si una nueva es superior, reemplaza a la anterior).
   - Actualizar `manifest/skills-manifest.json`, `skills.MD` y `README.md`, validar idempotencia, hacer commit limpio y subir al remoto.

---

## Dependencias de Runtime Local (Opcionales, Bajo Demanda)

El setup de skills solo requiere `git` y `python 3.10+`. Instala los runtimes de video solo cuando ejecutes un proyecto concreto:

```powershell
# Binarios base (Windows con winget)
winget install Gyan.FFmpeg
winget install yt-dlp.yt-dlp

# Python (en entorno virtual dedicado)
pip install faster-whisper Pillow librosa scipy soundfile
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
# Voz actuada local GPU (CUDA): pip install torch torchaudio qwen-tts

# Node / Web / Motion engines
npm install -g @playwright/cli
# Proyectos Remotion: npx create-video@latest
```
