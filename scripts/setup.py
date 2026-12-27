#!/usr/bin/env python3
"""Check the tracked library offline or export a selection without overwriting edits."""
import argparse
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from audit import LIBRARY, check_tree, load_manifest


def export_files(entries, target, check):
    if target == LIBRARY:
        return
    if target.is_relative_to(LIBRARY) or LIBRARY.is_relative_to(target):
        raise ValueError("Choose a destination separate from the source library")
    # Check the complete selection before writing to avoid partially replacing a library.
    missing = []
    for entry in entries:
        for src in (LIBRARY / entry["target"]).rglob("*"):
            if not src.is_file():
                continue
            dst = target / src.relative_to(LIBRARY)
            if dst.is_symlink() or dst.resolve() != dst:
                raise ValueError(f"Linked destination: {dst}")
            if not dst.exists():
                missing.append((src, dst))
            elif not dst.is_file() or dst.read_bytes() != src.read_bytes():
                raise ValueError(f"Different file, left untouched: {dst}")
    if check and missing:
        raise ValueError(f"{len(missing)} files missing, including {missing[0][1]}")
    for src, dst in missing:
        dst.parent.mkdir(parents=True, exist_ok=True)
        with src.open("rb") as reader, dst.open("xb") as writer:
            shutil.copyfileobj(reader, writer)
        shutil.copymode(src, dst)


def main():
    if sys.argv[1:2] == ["originals"]:
        import adapted
        return adapted.main(sys.argv[2:])
    parser = argparse.ArgumentParser(description=__doc__,
                                     epilog="Optional upstream tools: setup.py originals --help")
    select = parser.add_mutually_exclusive_group()
    select.add_argument("--only", help="Package id")
    select.add_argument("--category", help="Category prefix, for example 03")
    parser.add_argument("--target-dir", type=Path, default=LIBRARY)
    parser.add_argument("--check", action="store_true", help="Read only")
    parser.add_argument("--sources", action="store_true", help="List pinned source URLs")
    args = parser.parse_args()
    try:
        data = load_manifest()
        entries = [e for e in data["entries"] if (args.only is None or e["id"] == args.only)
                   and (args.category is None or e["category"].startswith(args.category))]
        if not entries:
            parser.error("No matching packages")
        full = len(entries) == len(data["entries"])
        errors, count = check_tree(LIBRARY, entries, strict=full)
        if errors:
            raise ValueError("\n".join(errors))
        target = args.target_dir.resolve()
        export_files(entries, target, args.check)
        if target != LIBRARY:
            errors, count = check_tree(target, entries, strict=full)
            if errors:
                raise ValueError("\n".join(errors))
        if args.sources:
            for entry in entries:
                revisions = dict.fromkeys((s["repo"], s["revision"]) for s in entry.get("sources", []))
                optional = data["runtime"]["sources"].get(entry["id"])
                if optional:
                    revisions[entry["sources"][0]["repo"], optional["revision"]] = None
                for repo, revision in revisions:
                    print(f"{entry['id']} https://github.com/{repo}/tree/{revision}")
        print(f"CHECK OK | Packages: {len(entries)} | SKILL.md: {count} | {target}")
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
