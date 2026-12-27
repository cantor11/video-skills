# Video Skills

[Elegir una skill](skills.MD) · [Preparar un proyecto](engine.md) · [Mantener el catálogo](AGENTS.md)

**89 paquetes y 369 archivos `SKILL.md` en una sola carpeta [skills/](skills/).** Las guías, referencias y utilidades seleccionadas vienen en el clon. Un paquete puede reunir varias guías, por ejemplo, las de iluminación, materiales y cámaras de Three.js.

## Primer uso

```sh
git clone https://github.com/cantor11/video-skills.git
cd video-skills
python scripts/setup.py --check
python scripts/audit.py --portable
```

El clon contiene todas las guías del catálogo. La comprobación `--portable` usa Git y debe indicar `Local only: 0` y `Failures: 0`. Para leer una guía basta abrir su Markdown. Para ejecutar los ejemplos consulta las [dependencias y adaptaciones](engine.md#cobertura-del-clon). La validación requiere Python 3.10 o posterior, sin dependencias de terceros. En macOS y Linux puedes usar `python3`. Los lanzadores equivalentes son `.\scripts\setup.ps1` y `./scripts/setup.sh`. El instalador verifica la copia local sin descargar, podar ni regenerar paquetes. Las herramientas de producción se instalan por separado según el proyecto.

Si vienes del instalador anterior, clona en una carpeta nueva. Conserva cualquier biblioteca local generada hasta comparar tus cambios. Una copia antigua puede contener archivos sin seguimiento que coincidan con las nuevas rutas.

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

El [manifiesto](manifest/skills-manifest.json) identifica cada paquete, su capacidad y el número de guías. `sources` registra el repositorio y la revisión de referencia. Las fuentes con `reference_only` sirven de referencia para guías propias. Un paquete puede combinar estas guías con módulos de terceros. Las selecciones de terceros conservan sus avisos y licencias en el paquete. Las condiciones pueden variar por proyecto y recurso.

## Encontrar o añadir una guía

Usa `python scripts/catalog.py --find remotion` para buscar por nombre, ruta o capacidad. El resultado distingue las guías de Git de las que empiezan por `skills/.local/`. El [catálogo](skills.MD) enlaza cada módulo por su nombre. Las pautas visuales complementarias están en [estilos](styles/ps1-low-poly-horror.md).

Para compartir una guía, registra su paquete en el manifiesto, añádela en su categoría y ejecuta `python scripts/catalog.py --write`. El comando actualiza los recuentos publicados y los enlaces sin alterar las guías. Después de preparar los cambios en Git, ejecuta `python scripts/audit.py --portable`. Si falla, compara el contenido y la procedencia antes de mover cualquier archivo.

Usa solo por petición expresa la carpeta privada `skills/.local/<categoría>/<paquete>/`. El mismo comando genera `skills/.local/INDEX.md` exclusivamente en ese equipo. Las exportaciones, el catálogo público y Git excluyen ese contenido. Los nombres de guía deben ser únicos entre los dos ámbitos.

## Ejemplos de uso

- **Montar un reel**. Abre [Ghost Editor](skills/03-video-editing-and-shorts/ghost-editor/SKILL.md), genera los tiempos con [Faster-Whisper](skills/05-audio-sfx-transcription-and-media/faster-whisper/SKILL.md) y valida los [subtítulos](skills/03-video-editing-and-shorts/captions-media-accessibility/SKILL.md).
- **Preparar una serie**. Usa [continuidad](skills/07-quality-tokens-memory-and-anti-slop/asset-continuity-management/SKILL.md) para mantener personajes, escenarios y materiales entre episodios.
- **Trabajar con otro idioma**. Usa [doblaje](skills/05-audio-sfx-transcription-and-media/localization-dubbing-production/SKILL.md) y verifica el [paquete de entrega](skills/03-video-editing-and-shorts/media-qc-delivery/SKILL.md) por idioma.

## Comandos de mantenimiento

```sh
python scripts/setup.py
python scripts/setup.py --only remotion-official --sources
python scripts/setup.py --category 05 --check
python scripts/setup.py --only captions-media-accessibility --target-dir ../seleccion
python scripts/setup.py --only captions-media-accessibility --target-dir ../seleccion --check
python scripts/audit.py --manifest-only
```

Usa un destino nuevo o una exportación idéntica. La copia conserva la estructura por categoría y se detiene si encuentra un archivo distinto. `--check` solo lee. Para actualizar una biblioteca publicada, usa Git. La incorporación de nuevas revisiones se hace por selección y revisión según [AGENTS.md](AGENTS.md).
