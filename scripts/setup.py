#!/usr/bin/env python3
"""
Idempotent, cross-platform setup and sync engine for video-skills.
Reads manifest/skills-manifest.json, fetches upstream skills cleanly (shallow/sparse,
zero nested .git, zero demo media bloat, zero malicious test fixtures), overlays
studio custom-skills/, and prunes stale directories so repeated runs converge to the
exact same state.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "manifest" / "skills-manifest.json"
CUSTOM_ROOT = REPO_ROOT / "custom-skills"

SKIP_DIR_NAMES = {
    ".git",
    ".github",
    "node_modules",
    "tests",
    "test",
    "fixtures",
    "eval",
    "examples",
    "demo",
    "demos",
    "__pycache__",
}
MEDIA_EXTS = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".gif"}
MAX_FILE_BYTES = 5 * 1024 * 1024  # 5 MB ceiling per file inside skills/


def _handle_remove_readonly(func, path, exc_info):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except OSError:
        pass


def rmtree_safe(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path, onerror=_handle_remove_readonly)


def run_git(args: list[str], cwd: Path | None = None, timeout: int = 180) -> subprocess.CompletedProcess:
    cmd = ["git", "-c", "core.longpaths=true", *args]
    return subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )


def strip_unwanted(root: Path) -> None:
    for dirpath, dirnames, filenames in os.walk(root, topdown=True):
        dp = Path(dirpath)
        for d in list(dirnames):
            if d == ".git" or d in {"tests", "fixtures", "node_modules"}:
                rmtree_safe(dp / d)
                dirnames.remove(d)
        for f in filenames:
            fp = dp / f
            try:
                ext = fp.suffix.lower()
                sz = fp.stat().st_size
                if (ext in MEDIA_EXTS and sz > 512 * 1024) or sz > MAX_FILE_BYTES:
                    fp.unlink(missing_ok=True)
            except OSError:
                pass


def copy_tree_clean(src: Path, dst: Path) -> None:
    if src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        return
    dst.mkdir(parents=True, exist_ok=True)
    for item in src.iterdir():
        if item.name in {".git", "node_modules", "__pycache__"}:
            continue
        target = dst / item.name
        if item.is_dir():
            copy_tree_clean(item, target)
        else:
            ext = item.suffix.lower()
            try:
                sz = item.stat().st_size
            except OSError:
                continue
            if (ext in MEDIA_EXTS and sz > 512 * 1024) or sz > MAX_FILE_BYTES:
                continue
            shutil.copy2(item, target)


def clone_source(repo: str, clone_dir: Path, mode: str, include: list[str] | None) -> None:
    url = f"https://github.com/{repo}.git"
    last_err = ""
    for attempt in range(2):
        rmtree_safe(clone_dir)
        if mode == "sparse" and include:
            res = run_git(["clone", "--depth", "1", "--filter=blob:none", "--no-checkout", url, str(clone_dir)])
            if res.returncode == 0:
                res2 = run_git(["sparse-checkout", "set", "--no-cone", *include], cwd=clone_dir)
                if res2.returncode == 0:
                    res3 = run_git(["checkout"], cwd=clone_dir)
                    if res3.returncode == 0:
                        return
                    last_err = res3.stderr
                else:
                    last_err = res2.stderr
            else:
                last_err = res.stderr
        else:
            res = run_git(["clone", "--depth", "1", "--filter=blob:none", url, str(clone_dir)])
            if res.returncode == 0:
                return
            last_err = res.stderr
        time.sleep(1.5)
    raise RuntimeError(f"git clone failed for {repo}: {last_err.strip()[:300]}")


def extract_git_source(spec: dict[str, Any], dest_dir: Path, tmp_root: Path) -> None:
    repo = spec["repo"]
    mode = spec.get("mode", "skills-filter")
    include = spec.get("include") or []
    skill_names = spec.get("skill_names") or []

    slug = repo.replace("/", "__") + "_" + str(abs(hash((repo, dest_dir.name))))[:6]
    clone_dir = tmp_root / slug
    clone_source(repo, clone_dir, mode, include)

    dest_dir.mkdir(parents=True, exist_ok=True)

    if mode == "sparse":
        for rel in include:
            src_path = clone_dir / rel
            if src_path.exists():
                copy_tree_clean(src_path, dest_dir / rel)
    elif mode == "full-clean":
        for item in clone_dir.iterdir():
            if item.name in SKIP_DIR_NAMES:
                continue
            copy_tree_clean(item, dest_dir / item.name)
    elif mode == "skills-filter":
        all_skills = []
        for sm in sorted(clone_dir.rglob("SKILL.md")):
            parts = set(sm.relative_to(clone_dir).parts)
            if parts & {".git", "tests", "test", "fixtures", "node_modules"}:
                continue
            all_skills.append(sm)

        seen_targets: set[str] = set()
        if skill_names:
            for sm in all_skills:
                parent_name = sm.parent.name
                if parent_name in skill_names and parent_name not in seen_targets:
                    seen_targets.add(parent_name)
                    copy_tree_clean(sm.parent, dest_dir / parent_name)
        else:
            for sm in all_skills:
                if sm.parent == clone_dir:
                    for item in clone_dir.iterdir():
                        if item.name in SKIP_DIR_NAMES:
                            continue
                        copy_tree_clean(item, dest_dir / item.name)
                else:
                    parent_name = sm.parent.name
                    if parent_name not in seen_targets:
                        seen_targets.add(parent_name)
                        copy_tree_clean(sm.parent, dest_dir / parent_name)
    else:
        raise ValueError(f"Unsupported mode: {mode}")

    strip_unwanted(dest_dir)
    rmtree_safe(clone_dir)


def sync_entry(entry: dict[str, Any], skills_root: Path, tmp_root: Path) -> tuple[str, int, str]:
    entry_id = entry["id"]
    rel_target = entry["target"]
    final_dir = skills_root / rel_target
    staging_dir = tmp_root / f"stage_{entry_id}"
    rmtree_safe(staging_dir)
    staging_dir.mkdir(parents=True, exist_ok=True)

    source_type = entry["source_type"]
    if source_type == "custom":
        src = CUSTOM_ROOT / rel_target
        if not src.exists():
            raise FileNotFoundError(f"Missing custom skill source: {src}")
        copy_tree_clean(src, staging_dir)
    elif source_type == "git":
        extract_git_source(entry, staging_dir, tmp_root)
    elif source_type == "git-multi":
        for sub in entry["sources"]:
            sub_dest = staging_dir / sub["subtarget"]
            extract_git_source(sub, sub_dest, tmp_root)
    else:
        raise ValueError(f"Unknown source_type: {source_type}")

    # Overlay custom wrapper SKILL.md if declared
    if entry.get("custom_overlay"):
        overlay_src = CUSTOM_ROOT / rel_target
        if not overlay_src.exists():
            raise FileNotFoundError(f"Missing custom overlay: {overlay_src}")
        copy_tree_clean(overlay_src, staging_dir)

    strip_unwanted(staging_dir)

    skill_mds = list(staging_dir.rglob("SKILL.md"))
    if not skill_mds:
        raise RuntimeError(f"Entry '{entry_id}' produced 0 SKILL.md files")

    # Atomic swap into final destination
    final_dir.parent.mkdir(parents=True, exist_ok=True)
    rmtree_safe(final_dir)
    shutil.move(str(staging_dir), str(final_dir))

    return entry_id, len(skill_mds), rel_target


def prune_orphans(manifest: dict[str, Any], skills_root: Path) -> list[str]:
    expected_targets = {e["target"].replace("\\", "/") for e in manifest["entries"]}
    expected_cats = set(manifest["categories"])
    pruned: list[str] = []

    if not skills_root.exists():
        return pruned

    for cat_dir in list(skills_root.iterdir()):
        if cat_dir.name == ".sync-state.json":
            continue
        if not cat_dir.is_dir():
            cat_dir.unlink(missing_ok=True)
            pruned.append(cat_dir.name)
            continue
        if cat_dir.name not in expected_cats:
            rmtree_safe(cat_dir)
            pruned.append(cat_dir.name)
            continue
        for pkg_dir in list(cat_dir.iterdir()):
            rel = f"{cat_dir.name}/{pkg_dir.name}"
            if rel not in expected_targets:
                rmtree_safe(pkg_dir) if pkg_dir.is_dir() else pkg_dir.unlink(missing_ok=True)
                pruned.append(rel)
    return pruned


def check_drift(manifest: dict[str, Any], skills_root: Path) -> int:
    expected_targets = {e["target"].replace("\\", "/") for e in manifest["entries"]}
    missing = []
    empty = []
    for e in manifest["entries"]:
        p = skills_root / e["target"]
        if not p.exists():
            missing.append(e["target"])
        elif not list(p.rglob("SKILL.md")):
            empty.append(e["target"])

    extras = []
    if skills_root.exists():
        for cat_dir in skills_root.iterdir():
            if not cat_dir.is_dir():
                continue
            for pkg_dir in cat_dir.iterdir():
                rel = f"{cat_dir.name}/{pkg_dir.name}"
                if rel not in expected_targets:
                    extras.append(rel)

    if not missing and not empty and not extras:
        print(f"CHECK OK: {len(expected_targets)} manifest packages present and synced in {skills_root}")
        return 0
    if missing:
        print("MISSING:", ", ".join(missing))
    if empty:
        print("EMPTY (0 SKILL.md):", ", ".join(empty))
    if extras:
        print("ORPHANED (not in manifest):", ", ".join(extras))
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Idempotent setup and sync for video-skills.")
    parser.add_argument("--target-dir", type=Path, default=REPO_ROOT / "skills", help="Destination skills directory.")
    parser.add_argument("--only", type=str, default="", help="Sync only a single manifest entry id.")
    parser.add_argument("--category", type=str, default="", help="Sync only entries whose category starts with this prefix (e.g. 03).")
    parser.add_argument("--workers", type=int, default=6, help="Parallel clone workers (default: 6).")
    parser.add_argument("--no-prune", action="store_true", help="Do not delete directories absent from the manifest.")
    parser.add_argument("--check", action="store_true", help="Verify sync state without modifying files.")
    args = parser.parse_args()

    if not MANIFEST_PATH.exists():
        print(f"ERROR: Manifest not found at {MANIFEST_PATH}", file=sys.stderr)
        return 2

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    skills_root: Path = args.target_dir.resolve()

    if args.check:
        return check_drift(manifest, skills_root)

    entries = manifest["entries"]
    if args.only:
        entries = [e for e in entries if e["id"] == args.only]
        if not entries:
            print(f"ERROR: Unknown entry id '{args.only}'", file=sys.stderr)
            return 2
    elif args.category:
        entries = [e for e in entries if e["category"].startswith(args.category)]
        if not entries:
            print(f"ERROR: No entries match category prefix '{args.category}'", file=sys.stderr)
            return 2

    skills_root.mkdir(parents=True, exist_ok=True)
    for cat in manifest["categories"]:
        (skills_root / cat).mkdir(parents=True, exist_ok=True)

    print(f"Syncing {len(entries)} skill packages into {skills_root} (workers={args.workers})...")
    t0 = time.time()
    errors: list[tuple[str, str]] = []
    synced_summary: dict[str, int] = {}

    with tempfile.TemporaryDirectory(prefix="video_skills_sync_") as tmp:
        tmp_root = Path(tmp)
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            futures = {pool.submit(sync_entry, e, skills_root, tmp_root): e["id"] for e in entries}
            for fut in concurrent.futures.as_completed(futures):
                eid = futures[fut]
                try:
                    entry_id, count, rel = fut.result()
                    synced_summary[entry_id] = count
                    print(f"  [OK] {entry_id:<30} -> {rel} ({count} SKILL.md)")
                except Exception as exc:
                    errors.append((eid, str(exc)))
                    print(f"  [FAIL] {eid}: {exc}", file=sys.stderr)

    pruned: list[str] = []
    if not args.no_prune and not args.only and not args.category:
        pruned = prune_orphans(manifest, skills_root)
        if pruned:
            print(f"Pruned {len(pruned)} obsolete/redundant directories: {', '.join(pruned)}")

    state = {
        "schema_version": manifest["schema_version"],
        "synced_at_utc": datetime.now(timezone.utc).isoformat(),
        "packages_synced": len(synced_summary),
        "total_skill_mds": sum(synced_summary.values()),
        "pruned": pruned,
        "errors": errors,
    }
    (skills_root / ".sync-state.json").write_text(json.dumps(state, indent=2), encoding="utf-8")

    elapsed = time.time() - t0
    print(f"\nDone in {elapsed:.1f}s | Synced: {len(synced_summary)}/{len(entries)} | SKILL.md: {sum(synced_summary.values())} | Errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
