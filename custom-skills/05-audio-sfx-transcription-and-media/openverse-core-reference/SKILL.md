---
name: openverse-core-reference
description: Openverse (WordPress/openverse) REST API reference for sourcing Creative Commons and Public Domain images and audio assets with automated license filtering and attribution. Companion to openverse-sfx.
---

# Openverse Media Sourcing Reference (`WordPress/openverse`)

Upstream monorepo: `https://github.com/WordPress/openverse`
Public API base URL: `https://api.openverse.org/v1/`
Companion agent skill (audio/SFX + beat-matching + FFmpeg mixing): `../openverse-sfx/skills/openverse-sfx/SKILL.md`

## When to Use This Skill
- Sourcing openly licensed **images** (photography, archival editorial cutouts, illustrations, textures) or **audio** (SFX, ambient beds, CC0 music) for video production without API keys or copyright risk.
- Note: Openverse indexes **images and audio**, not video clips. For CC0/public-domain stock video footage, pair with OpenMontage archival paths (Wikimedia Commons / Archive.org).

## Core API Endpoints (Zero-Key Anonymous Access Supported)

### 1. Search Creative Commons / Public Domain Images
```bash
curl -s "https://api.openverse.org/v1/images/?q=vintage+newspaper+texture&license_type=commercial,modification&page_size=10"
```

### 2. Search Openly Licensed Audio / SFX
```bash
curl -s "https://api.openverse.org/v1/audio/?q=camera+shutter&license=cc0,pdm&page_size=10"
```

### Useful Query Parameters
- `q`: Search keyword string.
- `license`: `cc0`, `pdm`, `by`, `by-sa`, `by-nc`, `by-nd`. Prefer `cc0,pdm` when zero attribution is required, or `cc0,pdm,by` when attribution is acceptable.
- `license_type`: `commercial`, `modification`.
- `category` (images): `photograph`, `illustration`, `digitized_artwork`.
- `aspect_ratio` (images): `tall`, `wide`, `square`.
- `length` (audio): `shortest`, `short`, `medium`, `long`.

## Mandatory Attribution Hygiene
Whenever downloading assets with `by` or `by-sa` licenses, record into `credits.txt`:
- Asset `title`
- `creator` and `creator_url`
- `license` and `license_version` (`license_url`)
- Source `foreign_landing_url`
