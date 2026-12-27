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
5. Actualiza el manifiesto, la matriz, las rutas y flujos del catálogo, la guía de motores y los recuentos. Comprueba los enlaces y el resultado en un clon nuevo.

## Verificación y Git

Ejecuta dos veces el ciclo completo. Las dos pasadas deben validar el mismo árbol sin modificarlo.

```sh
python scripts/setup.py
python scripts/audit.py
python scripts/setup.py --check
```

Prueba también `.\scripts\setup.ps1` en Windows y `./scripts/setup.sh` en Bash. Revisa el origen de los archivos, permisos, licencias y `git diff --cached --check`. Haz un commit convencional en español por cambio completo. Publica en el remoto y rama autorizados con avance rápido. Informa de cambios, límites, recuentos, hash y resultado de la publicación.
