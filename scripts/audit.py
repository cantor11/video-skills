#!/usr/bin/env python3
"""Validate the bundled catalog without fetching or running any skill."""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
import catalog

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "skills"
MANIFEST = ROOT / "manifest/skills-manifest.json"
DOCS = ("README.md", "AGENTS.md", "skills/README.md")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*")
BLOCKED = {".git", "node_modules", "fixtures", "tests", "test", ".env", ".venvs", ".cache"}
MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".gif", ".mp3", ".wav"}


def load_manifest():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = data["entries"]
    categories = data["categories"]
    if not entries or set(categories) != set(data["category_titles"]) or len(set(categories)) != len(categories) or not all(
        re.fullmatch(r"0[1-8]-[a-z0-9-]+", cat) for cat in categories
    ):
        raise ValueError("Empty catalog or invalid categories")
    for key in ("id", "target", "capability_id"):
        for value, count in Counter(e[key] for e in entries).items():
            if not value or count != 1:
                raise ValueError(f"Duplicate or empty {key}: {value}")
    seen = set()
    for e in entries:
        if (e["category"] not in categories or not SLUG.fullmatch(e["id"])
                or e["target"] != f"{e['category']}/{e['id']}" or not e["distinct_role"]):
            raise ValueError(f"Invalid entry: {e['id']}")
        if not isinstance(e["skill_count"], int) or e["skill_count"] < 1:
            raise ValueError(f"Empty package: {e['id']}")
        if e.get("review", "APPROVE") not in ("APPROVE", "CAUTION"):
            raise ValueError(f"Invalid review: {e['id']}")
        if e.get("review") == "CAUTION" and not e.get("review_note"):
            raise ValueError(f"Missing caution details: {e['id']}")
        for source in e.get("sources", []):
            if not re.fullmatch(r"[\w.-]+/[\w.-]+", source["repo"]) or not re.fullmatch(
                r"[0-9a-f]{40}", source["revision"]
            ):
                raise ValueError(f"Invalid source: {e['id']}")
            for path in source.get("paths", ["."]):
                key = (source["repo"].lower(), path)
                if key in seen:
                    raise ValueError(f"Duplicate source: {key}")
                seen.add(key)
    return data


def check_tree(root, entries, strict=True):
    errors, names = [], {}
    expected = {e["target"] for e in entries}
    if strict:
        categories = {e["category"] for e in entries}
        for cat in root.iterdir():
            if cat.name == "README.md" and cat.is_file() and not cat.is_symlink():
                continue
            if cat.name == ".local" and cat.is_dir() and not cat.is_symlink():
                continue
            if cat.name not in categories or not cat.is_dir() or cat.is_symlink():
                errors.append(f"Unexpected path: {cat}")
                continue
            for pkg in cat.iterdir():
                if pkg.relative_to(root).as_posix() not in expected:
                    errors.append(f"Orphan: {pkg}")
    for entry in entries:
        package = root / entry["target"]
        if not package.is_dir() or package.is_symlink() or package.parent.is_symlink():
            errors.append(f"Missing or linked package: {package}")
            continue
        for source in entry.get("sources", []):
            if not source.get("reference_only"):
                license_path = package / source.get("subtarget", "") / source["license"]
                if not license_path.is_file():
                    errors.append(f"Missing license: {license_path}")
        count = 0
        for path in package.rglob("*"):
            if (path.is_symlink() or path.name.lower() in BLOCKED or path.name.startswith(".env.")
                    or (entry["id"] == "roblox-ai-skills" and path.name.casefold() == "local.md")
                    or path.suffix.lower() in MEDIA):
                errors.append(f"Excluded path: {path}")
            elif path.is_file() and path.stat().st_size > 5 * 1024 * 1024:
                errors.append(f"Oversized file: {path}")
            elif path.name.casefold() == "skill.md" and path.name != "SKILL.md":
                errors.append(f"Use exact case SKILL.md: {path}")
            elif path.name == "SKILL.md":
                count += 1
                body = path.read_text(encoding="utf-8")
                front = body.split("\n---\n", 1)
                if not entry.get("sources") or all(
                    s.get("reference_only") for s in entry["sources"]
                ):
                    if EMOJI.search(body):
                        errors.append(f"Emoji: {path}")
                # Ignore sample output and placeholders in fenced code.
                prose = re.sub(r"(?ms)^`{3}.*?^`{3}", "", body)
                for link in re.findall(r"\]\(([^)#\s]+)", prose):
                    if ":" not in link and not (path.parent / link).exists():
                        errors.append(f"Broken link in {path}: {link}")
                name = re.search(r"^name:[ \t]*(.+)$", front[0], re.M)
                if (len(front) != 2 or not front[0].startswith("---\n") or not name
                        or not re.search(r"^description:[ \t]*\S", front[0], re.M)
                        or len(front[1].strip()) < 50):
                    errors.append(f"Invalid SKILL.md: {path}")
                    continue
                key = name[1].strip(" '\"").casefold()
                if key in names:
                    errors.append(f"Duplicate skill name {key}: {path} and {names[key]}")
                names[key] = path
        if count != entry["skill_count"]:
            errors.append(f"{entry['id']}: expected {entry['skill_count']} skills, found {count}")
    return errors, len(names)


def check_docs(data, root, manifest_only):
    errors = []
    files = [ROOT / doc for doc in DOCS] + [MANIFEST]
    files += [f for f in (ROOT / "scripts").iterdir() if f.is_file()]
    for path in files:
        content = path.read_text(encoding="utf-8")
        if EMOJI.search(content):
            errors.append(f"Emoji: {path}")
        if path.relative_to(ROOT).as_posix() in DOCS:
            for link in re.findall(r"\]\(([^)#]+)", content):
                if "://" in link:
                    continue
                target = (path.parent / link).resolve()
                if target.is_relative_to(LIBRARY):
                    if manifest_only or target == LIBRARY / "README.md":
                        continue
                    target = root / target.relative_to(LIBRARY)
                if not target.exists():
                    errors.append(f"Broken link in {path.name}: {link}")
    router = (ROOT / "skills/README.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    originals = {name for source in data["runtime"]["sources"].values() for name in source["modules"]}
    rows = set(re.findall(r"^\| ([a-z0-9-]+) \|", router.partition("## Originales")[2].partition("## Comandos")[0], re.M))
    for name in sorted(originals ^ rows):
        errors.append(f"Original missing in manifest or documentation: {name}")
    for script in (ROOT / "scripts").iterdir():
        if script.is_file() and f"](../scripts/{script.name})" not in router:
            errors.append(f"Undocumented script: {script.name}")
    total = sum(e["skill_count"] for e in data["entries"])
    if f"{len(data['entries'])} paquetes y {total} archivos" not in readme:
        errors.append("Stale README total")
    for e in data["entries"]:
        prefix = f"({e['target']}/"
        if not any(prefix in line and e["capability_id"] in line
                   and e["distinct_role"] in line and f" | {e['skill_count']} | " in line
                   for line in router.splitlines()):
            errors.append(f"Missing catalog row: {e['id']}")
    for cat in data["categories"]:
        group = [e for e in data["entries"] if e["category"] == cat]
        count = sum(e["skill_count"] for e in group)
        if f"(skills/{cat}/) | {len(group)} | {count} |" not in readme:
            errors.append(f"Stale README counts: {cat}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=LIBRARY)
    parser.add_argument("--manifest-only", action="store_true")
    parser.add_argument("--tracked", action="store_true", help="Compare public files against the Git index")
    parser.add_argument("--portable", action="store_true",
                        help="Require all guides in Git and no unstaged catalog changes")
    args = parser.parse_args()
    if args.portable:
        args.tracked = True
    if args.tracked and (args.manifest_only or args.skills_dir.resolve() != LIBRARY):
        parser.error("--tracked and --portable require the full repository library")
    try:
        data = load_manifest()
        entries = data["entries"]
        from adapted import load_spec
        load_spec(data, None if args.manifest_only else args.skills_dir)
        errors = check_docs(data, args.skills_dir, args.manifest_only)
        count = "skipped"
        if not args.manifest_only:
            issues, count = check_tree(args.skills_dir, entries)
            errors.extend(issues)
            if not errors:
                groups = catalog.inventory(data, args.skills_dir)
                outputs = catalog.documents(data, args.skills_dir, ROOT, groups)
                for path in catalog.stale_files(outputs):
                    errors.append(f"Stale index: {path}. Run python scripts/catalog.py --write")
                local = len(groups[".local"])
                print(f"Local only: {local}")
                if args.portable and local:
                    errors.append(f"{local} local-only guides would be absent from a clone")
            if args.tracked:
                errors.extend(catalog.check_tracking(ROOT, LIBRARY))
            if args.portable:
                # A valid working copy may differ from what the next commit will ship.
                paths = ["skills", "manifest", "scripts", ".gitignore", *DOCS]
                changed = subprocess.check_output(
                    ["git", "diff", "--name-only", "-z", "--", *paths], cwd=ROOT
                )
                errors.extend(f"Unstaged: {p}" for p in changed.decode().split("\0") if p)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"[FAIL] {exc}")
        return 1
    caps = len({e["capability_id"] for e in entries})
    print(f"AUDIT | Entries: {len(entries)} | Unique capabilities: {caps} | "
          f"SKILL.md: {count} | Failures: {len(errors)}")
    for error in errors:
        print(f"[FAIL] {error}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
