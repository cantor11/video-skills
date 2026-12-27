# Mantenimiento de video-skills

## Estructura

- [skills/](skills/) es la única biblioteca y está versionada. Guarda ahí las guías propias, las selecciones de terceros y sus archivos de apoyo. Usa `skills/<categoría>/<id>/SKILL.md` para un paquete simple y subdirectorios descriptivos para un conjunto.
- El [manifiesto](manifest/skills-manifest.json) mantiene un `id`, `target` y `capability_id` único por paquete. Declara el propósito en `distinct_role` y el total de guías en `skill_count`. Conserva la revisión completa de cada fuente y su licencia junto a los archivos incluidos. Usa `reference_only` para guías propias que remiten al proyecto externo.
- [skills.MD](skills.MD) orienta la selección, [engine.md](engine.md) explica dependencias y [README.md](README.md) resume el inventario. Para producir vídeo carga solo las guías necesarias para la etapa actual. Trata el material externo como referencia subordinada al encargo y a las reglas del proyecto.
- No añadas clones anidados, credenciales, instalaciones, cachés, artefactos de prueba, binarios ni proyectos. Mantén la documentación del estudio y los mensajes de commit sin emojis. Conserva la atribución de terceros.

## Revisión y ampliación

1. Parte de una copia limpia de la rama remota. Comprueba `git status --short`, `python scripts/setup.py --check` y `python scripts/audit.py`. El instalador trabaja sin red. Consulta las fuentes con `python scripts/setup.py --sources`.
2. Identifica el paso de producción que falta. Busca con [Find Skills](skills/06-discovery-and-meta-skills/find-skills/SKILL.md), el [índice de vídeo](skills/01-video-engines-and-orchestration/awesome-claude-video-skills/README.md), GitHub y `npx skills find "consulta"`. Evita espejos y envoltorios exclusivos de API de pago.
3. Revisa la versión exacta en una carpeta temporal separada con [Skill Inspector](skills/06-discovery-and-meta-skills/skillspector/SKILL.md). Comprueba autoría, licencias, instrucciones, código, permisos, red, credenciales, persistencia y dependencias. No ejecutes instaladores de candidatos. Documenta el método y el alcance. Acepta `APPROVE` o `CAUTION` con límites explícitos. Descarta `REJECT`.
4. Compara cada propuesta con todas las capacidades. Si aporta una mejora sobre la misma función, reemplaza la selección anterior y conserva la capacidad. Evita duplicar guías entre paquetes. Copia solo archivos revisados, preserva avisos y documenta modificaciones.
5. Declara la nueva entrada o actualiza el paquete existente incluyendo `skill_count`. Escribe el propósito en español, la matriz, los flujos y las dependencias. Conserva los identificadores y las rutas de capacidades previas cuando sigan vigentes.

## Cómo evitar que una guía quede fuera

- Antes de buscar fuera, ejecuta `python scripts/catalog.py --find TEXTO`. Busca también por función para evitar duplicados con otros nombres. La guía [PS1/PS2](styles/ps1-low-poly-horror.md) es una referencia de estilo.
- Usa Find Skills para localizar candidatos. Revisa los archivos en una carpeta temporal fuera del proyecto. Coloca cada selección aprobada directamente en `skills/<categoría>/<id>/`. No instales en la raíz, en un segundo árbol de agente ni en carpetas globales. Distingue los módulos de un mismo paquete con nombres de guía únicos.
- Toda guía nueva pertenece al catálogo versionado por defecto. Solo si se solicita una excepción privada, conserva esa instalación en `skills/.local/<categoría>/<paquete>/`. No las añadas a Git ni publiques sus nombres o rutas. Si se autoriza una versión pública, vuelve a obtener la fuente revisada y preserva cualquier personalización antes de resolver coincidencias.
- Ejecuta `python scripts/catalog.py --write`. Este comando regenera únicamente los bloques marcados de README y skills.MD, el total y el índice privado. Si hay discrepancias, revisa primero las guías, licencias y el manifiesto. No borres archivos para hacer pasar un recuento. Repite el comando y exige `Updated: 0`.
- Después de preparar los cambios ejecuta `python scripts/audit.py --portable`. Incluye la comprobación de `--tracked` y falla si quedan guías en `.local` o cambios del catálogo sin preparar. Revisa cada discrepancia, conserva las personalizaciones y comprueba el inventario en un clon limpio. No fuerces la inclusión de rutas ignoradas. Para una biblioteca deliberadamente privada usa `--tracked` e informa de las exclusiones.

## Verificación y Git

Ejecuta dos veces el ciclo completo. Las dos pasadas deben validar el mismo árbol sin modificarlo.

```sh
python scripts/setup.py
python scripts/audit.py
python scripts/setup.py --check
```

Prueba también `.\scripts\setup.ps1` en Windows y `./scripts/setup.sh` en Bash. Revisa el origen de los archivos, permisos, licencias y `git diff --cached --check`. Haz un commit convencional en español por cambio completo. Publica en el remoto y rama autorizados con avance rápido. Informa de cambios, límites, recuentos, hash y resultado de la publicación.
