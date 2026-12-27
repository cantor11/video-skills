"""Print a Markdown changelog from a GitHub releases JSON array."""
import json
import sys
from pathlib import Path


def changelog(releases):
    if not isinstance(releases, list):
        raise ValueError("Expected a JSON array of GitHub releases")
    lines = ["# Changelog", "", "All notable changes to this project.", ""]
    for release in releases[:50]:
        date = release["published_at"].split("T")[0]
        lines.append(f"## [{release['tag_name']}] - {date}")
        lines.extend(["", (release.get("body") or "").strip(), ""])
    return "\n".join(lines).rstrip()


if __name__ == "__main__":
    try:
        raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else sys.stdin.buffer.read()
        print(changelog(json.loads(raw)))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        sys.exit(f"Invalid releases: {exc}")
