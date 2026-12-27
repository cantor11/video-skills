# Instrucciones para agentes

## Usar la biblioteca

1. Trabaja desde la raíz. Ejecuta `python scripts/setup.py --check` y busca con `python scripts/catalog.py --find TEXTO`. El [catálogo](skills/README.md) reúne decisiones, motores, dependencias y guías. Abre solo los `SKILL.md` relevantes.
2. Las 29 adaptaciones funcionan como guías locales. Si la tarea requiere el procedimiento completo o un recurso ausente, aplica [Originales](skills/README.md#originales). Usa `python scripts/setup.py originals --skill NOMBRE --install`, comprueba con `--check`, localiza la carpeta con `--path` y aplica `--env` solo al subproceso de trabajo. Lee el original y sus referencias sin activar instrucciones globales. El directorio descargado no es otra biblioteca de agente.
3. Usa archivos de producción fuera de `skills/`. Respeta licencias, preferencias existentes y permisos de acceso. No envíes datos, actives telemetría, instales hooks, uses cuentas de pago ni publiques material por el mero hecho de consultar una guía. Comprueba el resultado en el formato de entrega.

## Mantener el catálogo

- Parte de una copia limpia del remoto. Comprueba `git status --short` antes de editar. Para nuevas incorporaciones consulta [Find Skills](skills/06-discovery-and-meta-skills/find-skills/SKILL.md), el [índice de vídeo](skills/01-video-engines-and-orchestration/awesome-claude-video-skills/README.md), GitHub y `npx skills find "consulta"`. Compara funciones y nombres antes de añadir un módulo. Evita espejos y duplicados.
- Inspecciona la revisión exacta en un directorio temporal con [Skill Inspector](skills/06-discovery-and-meta-skills/skillspector/SKILL.md). Revisa autoría, código, licencia, permisos, red, credenciales y persistencia sin ejecutar instaladores de candidatos. Conserva atribución y documenta modificaciones. Acepta `APPROVE` o `CAUTION` con límites explícitos. Descarta `REJECT`.
- Coloca cada guía en `skills/<categoría>/<id>/` o en un módulo del paquete. Declara `id`, `target`, `capability_id` únicos, `distinct_role`, `skill_count`, fuentes y revisión en [el manifiesto](manifest/skills-manifest.json). Usa `reference_only` para referencias externas. Si hay recursos opcionales, actualiza `runtime`, sus huellas y la matriz de instalación. Mantén las rutas previas siempre que sigan vigentes.
- Guarda en Git todas las guías aprobadas. Solo por petición expresa reserva una excepción en `skills/.local/`. Conserva personalizaciones antes de resolver coincidencias. No fuerces archivos ignorados. Excluye instalaciones, credenciales, medios, dependencias, binarios, pruebas de terceros y clones anidados. Mantén sin emojis los textos propios y commits.

## Verificar y publicar

Ejecuta dos veces el ciclo siguiente. La segunda regeneración debe indicar `Updated: 0`. Revisa los cambios antes de prepararlos. El catálogo genera solo las secciones marcadas, el total y, si existe, el índice privado.

```sh
python scripts/catalog.py --write
python scripts/setup.py
python scripts/audit.py
python scripts/setup.py --check
```

Tras preparar los archivos, ejecuta `python scripts/audit.py --portable` y `git diff --cached --check`. El modo portable comprueba el índice de Git, las guías locales y los cambios sin preparar. Para una excepción privada autorizada usa `--tracked` e informa de las exclusiones. Si cambiaste el instalador, prueba los dos lanzadores y repite la instalación de los perfiles afectados. Comprueba un clon limpio. Usa commits convencionales en español y publica únicamente en el remoto y rama autorizados, con avance rápido.
