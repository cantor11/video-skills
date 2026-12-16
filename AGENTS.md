# AGENTS.md — Autonomous Maintenance & Evolution Protocol (`video-skills`)

This repository is a **declarative, idempotent setup kit** for AI video creation skills. Upstream skill repositories are NEVER committed into Git; they are declared in `manifest/skills-manifest.json` and materialized cleanly into `skills/` by `scripts/setup.py`.

Any AI agent (Antigravity, Claude Code, Codex, OpenCode, Cursor, Gemini CLI) working in this repository MUST follow the protocols below.

---

## 1. Core Architectural Invariants

1. **Single Source of Truth (`manifest/skills-manifest.json`)**:
   - Every skill installed in `skills/` MUST be declared in `manifest/skills-manifest.json`.
   - Every entry MUST declare a strictly unique `id`, `target`, and `capability_id`.
   - Studio-authored skills or hub wrappers with no upstream repo live exclusively under `custom-skills/` (pure lightweight Markdown/scripts, never large binaries or media).
2. **Idempotency**:
   - Running `python scripts/setup.py` once, twice, or on a fresh machine MUST converge to the exact same `skills/` directory tree.
   - `skills/` is gitignored. Never force-add (`git add -f`) anything under `skills/`, `.venvs/`, `.cache/`, or `projects/`.
3. **Zero Redundancy / Non-Duplication Rule**:
   - **Prohibited**: adding a skill that does substantially the same job as an existing entry in `manifest/skills-manifest.json`.
   - **Allowed only under two conditions**:
     1. **New distinct capability**: it fills a genuine gap not covered by any existing `capability_id`.
     2. **Strict replacement (upgrade)**: it is objectively superior (better maintenance, higher quality, cleaner architecture) to an existing skill sharing that `capability_id` — in which case you MUST **replace and remove** the weaker entry from `manifest/skills-manifest.json` and `skills.MD`.
4. **Zero Spam, Zero Bloated Media, Zero Malicious Fixtures**:
   - Reject mirror/reupload spam farms on `skills.sh` and closed paid-API-only ad wrappers.
   - Strip `.git`, `tests/`, `fixtures/`, `node_modules/`, and heavy demo `.mp4`/`.gif` files (handled automatically by `scripts/setup.py`).
5. **Clean Technical Output**:
   - No emojis in `README.md`, `skills.MD`, `AGENTS.md`, `manifest/skills-manifest.json`, `scripts/*`, `custom-skills/*`, or commit messages.

---

## 2. Workflow A — Initial Setup or Drift Verification

When entering a fresh clone or before producing a video:

```powershell
# Windows PowerShell
.\scripts\setup.ps1
python scripts/audit.py
```

```bash
# macOS / Linux
./scripts/setup.sh
python3 scripts/audit.py
```

To check for drift without modifying disk:

```bash
python scripts/setup.py --check
```

---

## 3. Workflow B — Periodic Audit & Refresh of Existing Skills

Run this workflow when asked to update, refresh, or audit the suite:

1. **Re-sync all upstream sources idempotently**:
   ```bash
   python scripts/setup.py
   ```
2. **Inspect every entry for upstream changes**:
   - Check if any upstream repo failed to clone (archived, renamed, deleted, or moved `SKILL.md` paths).
   - Run `python scripts/audit.py`. If an upstream repo reorganized its internal paths or added/renamed `SKILL.md` files, update `manifest/skills-manifest.json` (`include` / `skill_names`) and the exact local path in `skills.MD`.
   - Review `skills/.sync-state.json` to confirm total synced packages and `SKILL.md` counts.
3. **Evaluate overlaps and staleness**:
   - If two entries have drifted into overlapping capabilities, consolidate them to the stronger single canonical package.
   - If an upstream repo is abandoned (>12 months stale with broken tooling) and a better modern successor exists, replace it cleanly.
4. **Update documentation**:
   - Keep `skills.MD` (Decision Matrix + Domain Catalog + Pipelines) and `README.md` (package counts and category summaries) 100% synchronized with `manifest/skills-manifest.json`.

---

## 4. Workflow C — Discovering & Adding Present-Day New Video Skills

Run this workflow when asked to find new skills developed in the current ecosystem that improve AI video creation:

### Step 1: Discovery Sweep
Use `skills/06-discovery-and-meta-skills/find-skills/SKILL.md` and local benchmarks:
1. Check `skills/01-video-engines-and-orchestration/awesome-claude-video-skills/README.md` (refreshed after running `python scripts/setup.py --only awesome-claude-video-skills`).
2. Run targeted `npx skills find "<query>"` sweeps across current video domains (`remotion`, `hyperframes`, `video editing`, `motion graphics`, `cinematography`, `storyboard`, `scriptwriting`, `3d`, `blender`, `tts`, `sfx`, `color grading`, `video qa`, `captions`).
3. Search GitHub for actively maintained, high-star, open-source agent video skills released recently.

### Step 2: Security & Quality Vetting Gate (Mandatory)
Before adding ANY candidate to `manifest/skills-manifest.json`, vet it with `skills/06-discovery-and-meta-skills/skillspector/skills/skill-inspector/SKILL.md`:
- Verify real upstream authorship (reject mirror/spam farms and unverified forks with inflated installs).
- Read the candidate's `SKILL.md` and scripts for prompt injection, hidden telemetry, credential reads, persistence hooks, or unpinned remote script execution.
- Only accept candidates with verdict `APPROVE` (or documented, bounded `CAUTION` with explicit notes). Never accept `REJECT`.

### Step 3: Non-Duplication Gate (Mandatory)
Compare the vetted candidate against every `capability_id` in `manifest/skills-manifest.json`:
- **No overlap?** Assign a clear new `capability_id` and `distinct_role` and add it to the right category (`01`..`08`).
- **Overlaps an existing entry?** Either:
  - **Skip** it if the existing skill is equal or better, OR
  - **Replace** the weaker skill (remove the old entry, add the superior replacement under the same `capability_id`, and update `skills.MD`).
- Never keep two skills doing substantially the same job.

### Step 4: Declarative Integration & Idempotency Verification
1. Update `manifest/skills-manifest.json`.
2. Update `skills.MD` (Quick Decision Matrix + Domain Catalog table + Pipelines if applicable) and `README.md`.
3. Run the full setup and audit loop TWICE to verify strict idempotency:
   ```bash
   python scripts/setup.py
   python scripts/audit.py
   python scripts/setup.py --check
   ```
4. Confirm `audit.py` exits with `0` (`0` failures, `0` broken paths, `0` nested `.git`, `0` duplicate `capability_id`, `0` emojis).

---

## 5. Workflow D — Git Commit & Push Protocol

When maintenance or skill additions are complete and `python scripts/audit.py` passes with exit code `0`:

1. Verify `git status` shows ONLY declarative/tracked files (`manifest/`, `custom-skills/`, `scripts/`, `skills.MD`, `README.md`, `AGENTS.md`, `.gitignore`) and ZERO files from `skills/`, `.venvs/`, `.cache/`, or `projects/`.
2. Stage and commit using Conventional Commits (in Spanish unless requested otherwise):
   - New skills added: `feat(manifest): agregar skills <nombres> y actualizar skills.MD`
   - Replacing/deduplicating skills: `refactor(manifest): reemplazar <vieja> por <nueva> y eliminar solapamientos`
   - Refreshing paths/docs: `chore(catalog): sincronizar rutas de skills.MD tras auditoria upstream`
3. Push to the remote repository (`origin main`):
   ```bash
   git push origin main
   ```
4. Report in your final summary:
   - Exact skills added, replaced, or removed (with `capability_id` and upstream repo).
   - `audit.py` verification metrics (`entries`, `unique capabilities`, `SKILL.md` count, `0` failures).
   - Commit short hash and push confirmation.
