# Video Skills

**89 paquetes y 369 archivos `SKILL.md` en [skills/](skills/README.md).** Busca una tarea, abre su guía y sigue los pasos en el proyecto de vídeo. Las guías se pueden leer sin instalar herramientas.

[Elegir por tarea](skills/README.md#matriz-de-decisión) · [Instalar originales y dependencias](skills/README.md#originales) · [Instrucciones para agentes](AGENTS.md)

## Primer uso

Con Git y Python 3.10 o posterior, desde una terminal ejecuta lo siguiente. En macOS y Linux puedes usar `python3`.

```sh
git clone https://github.com/cantor11/video-skills.git
cd video-skills
python scripts/setup.py --check
python scripts/catalog.py --find remotion-render
```

El primer comando de Python valida el clon sin red. El segundo muestra la ruta del Markdown que debes abrir. Por ejemplo, [remotion-render](skills/01-video-engines-and-orchestration/remotion-official/remotion-render/SKILL.md) explica cómo extraer un cuadro, probar un fragmento y exportar el máster.

## Cuando necesites las herramientas originales

Para las 29 guías adaptadas, elige una por nombre o quita `--skill remotion-render` para preparar las 29. La primera instalación descarga recursos y dependencias en una carpeta de usuario fuera del repositorio. Para los perfiles de vídeo y memoria instala antes Node.js 22.19 o posterior con npm.

```sh
python scripts/setup.py originals --skill remotion-render --install
python scripts/setup.py originals --skill remotion-render --check
python scripts/setup.py originals --skill remotion-render --path
```

Consulta [cómo usar el entorno, requisitos y límites por guía](skills/README.md#originales). Las cuentas, la configuración de agentes y el inicio de servicios quedan a cargo del usuario. Para verificar que no falte ninguna guía de Git, ejecuta `python scripts/audit.py --portable`.

## Catálogo

<!-- catalog:start -->
| Categoría | Paquetes | SKILL.md |
|---|---:|---:|
| [01 · Motores y orquestación](skills/01-video-engines-and-orchestration/) | 8 | 31 |
| [02 · Gráficos en movimiento y edición editorial](skills/02-motion-graphics-and-editorial/) | 8 | 84 |
| [03 · Montaje, subtítulos, color y entrega](skills/03-video-editing-and-shorts/) | 11 | 32 |
| [04 · Animación, 3D y captura](skills/04-3d-web-animation-and-capture/) | 19 | 90 |
| [05 · Audio, voz y recursos](skills/05-audio-sfx-transcription-and-media/) | 13 | 15 |
| [06 · Descubrimiento y seguridad](skills/06-discovery-and-meta-skills/) | 2 | 2 |
| [07 · Calidad, continuidad y contexto](skills/07-quality-tokens-memory-and-anti-slop/) | 13 | 90 |
| [08 · Guion y dirección](skills/08-scriptwriting-hooks-and-storytelling/) | 15 | 25 |
<!-- catalog:end -->

El [catálogo completo](skills/README.md#inventario) enlaza las guías. El [manifiesto único](manifest/skills-manifest.json) registra los paquetes, versiones y recursos opcionales.
