#!/usr/bin/env python3
"""
Strict integrity, anti-duplication, and documentation validator for video-skills.
Run after every setup, upgrade, or manifest edit before committing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "manifest" / "skills-manifest.json"
SKILLS_MD_PATH = REPO_ROOT / "skills.MD"
README_PATH = REPO_ROOT / "README.md"
AGENTS_PATH = REPO_ROOT / "AGENTS.md"
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF]")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate video-skills manifest, installed skills, and docs.")
    parser.add_argument("--skills-dir", type=Path, default=REPO_ROOT / "skills", help="Installed skills directory to audit.")
    parser.add_argument("--manifest-only", action="store_true", help="Audit manifest and docs without requiring skills/ to be populated.")
    args = parser.parse_args()

    failures: list[str] = []
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    entries = manifest.get("entries", [])
    categories = set(manifest.get("categories", []))

    # 1. Manifest schema & strict anti-duplication checks
    seen_ids: set[str] = set()
    seen_targets: set[str] = set()
    seen_caps: set[str] = set()
    seen_sources: set[tuple[str, tuple[str, ...]]] = set()

    for e in entries:
        eid = e.get("id", "")
        target = e.get("target", "")
        cap = e.get("capability_id", "")
        cat = e.get("category", "")

        if not eid or eid in seen_ids:
            failures.append(f"Duplicate or empty id: {eid}")
        seen_ids.add(eid)

        if not target or target in seen_targets:
            failures.append(f"Duplicate or empty target: {target}")
        seen_targets.add(target)

        if not cap or cap in seen_caps:
            failures.append(f"Duplicate or empty capability_id (overlapping skill): {cap} on {eid}")
        seen_caps.add(cap)

        if cat not in categories:
            failures.append(f"Unknown category '{cat}' on {eid}")

        if e.get("source_type") == "git":
            sig = (e["repo"].lower(), tuple(sorted(e.get("skill_names") or e.get("include") or ["*"])))
            if sig in seen_sources:
                failures.append(f"Duplicate upstream source {sig} on {eid}")
            seen_sources.add(sig)
        elif e.get("source_type") == "git-multi":
            for sub in e.get("sources", []):
                sig = (sub["repo"].lower(), tuple(sorted(sub.get("skill_names") or sub.get("include") or ["*"])))
                if sig in seen_sources:
                    failures.append(f"Duplicate upstream sub-source {sig} on {eid}/{sub.get('subtarget')}")
                seen_sources.add(sig)

        if e.get("source_type") == "custom" or e.get("custom_overlay"):
            cpath = REPO_ROOT / "custom-skills" / target
            if not cpath.exists():
                failures.append(f"Missing custom-skills path: custom-skills/{target}")

    # 2. Emoji hygiene across repo-authored files
    authored_files = [SKILLS_MD_PATH, README_PATH, AGENTS_PATH, MANIFEST_PATH]
    authored_files += sorted((REPO_ROOT / "scripts").glob("*.py"))
    authored_files += sorted((REPO_ROOT / "custom-skills").rglob("*.md"))
    for af in authored_files:
        if af.exists():
            hits = EMOJI_RE.findall(af.read_text(encoding="utf-8", errors="ignore"))
            if hits:
                failures.append(f"Emoji violation in {af.relative_to(REPO_ROOT)}: {hits[:5]}")

    # 3. Installed skills/ verification (unless --manifest-only)
    skills_root: Path = args.skills_dir.resolve()
    total_mds = 0
    if not args.manifest_only:
        if not skills_root.exists():
            failures.append(f"Skills directory does not exist: {skills_root}")
        else:
            nested_git = list(skills_root.rglob(".git"))
            if nested_git:
                failures.append(f"Found {len(nested_git)} nested .git directories inside {skills_root}")

            skill_mds = sorted(skills_root.rglob("SKILL.md"))
            total_mds = len(skill_mds)
            for sm in skill_mds:
                if sm.stat().st_size < 50:
                    failures.append(f"Empty/tiny SKILL.md (<50B): {sm.relative_to(skills_root)}")

            # Verify 1:1 parity between manifest targets and skills/
            for e in entries:
                p = skills_root / e["target"]
                if not p.exists():
                    failures.append(f"Missing installed package: {e['target']}")
                elif not list(p.rglob("SKILL.md")):
                    failures.append(f"Installed package has 0 SKILL.md: {e['target']}")

            for cat_dir in skills_root.iterdir():
                if not cat_dir.is_dir():
                    continue
                for pkg_dir in cat_dir.iterdir():
                    rel = f"{cat_dir.name}/{pkg_dir.name}"
                    if rel not in seen_targets:
                        failures.append(f"Orphaned/untracked package not in manifest: {rel}")

            # Verify every local skills/0X-... path in skills.MD resolves cleanly
            if SKILLS_MD_PATH.exists():
                md_text = SKILLS_MD_PATH.read_text(encoding="utf-8")
                refs = re.findall(r"`(skills/0[1-8]-[A-Za-z0-9_./\-*]+)`", md_text)
                for ref in refs:
                    rel_after = ref[len("skills/"):]
                    if "*" in rel_after:
                        if not list(skills_root.glob(rel_after)):
                            failures.append(f"Broken glob reference in skills.MD: {ref}")
                    else:
                        if not (skills_root / rel_after).exists():
                            failures.append(f"Broken path reference in skills.MD: {ref}")
                # Ensure every manifest target is referenced in skills.MD
                for e in entries:
                    if e["target"] not in md_text:
                        failures.append(f"Manifest entry '{e['id']}' ({e['target']}) is not documented in skills.MD")

    print(
        f"AUDIT SUMMARY | Entries: {len(entries)} | Unique capabilities: {len(seen_caps)} | "
        f"Installed SKILL.md: {total_mds} | Failures: {len(failures)}"
    )
    for f in failures:
        print(f"  [FAIL] {f}")

    if not failures and not args.manifest_only:
        print("\n--- CATEGORY SUMMARY ---")
        for cat in sorted(categories):
            cat_entries = [e for e in entries if e["category"] == cat]
            cat_mds = len(list((skills_root / cat).rglob("SKILL.md")))
            print(f"  {cat}: {len(cat_entries)} packages, {cat_mds} SKILL.md")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
