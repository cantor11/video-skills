#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Git Bash may find a Windows Store alias instead of a working interpreter.
for python_bin in python3 python; do
  if command -v "$python_bin" >/dev/null && "$python_bin" -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then
    exec "$python_bin" "$SCRIPT_DIR/setup.py" "$@"
  fi
done
echo "Python 3.10+ is required." >&2
exit 1
