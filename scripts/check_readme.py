"""Check that the README's table lists the dependencies in pyproject.toml."""

import re
import sys
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parent.parent
pyproject = tomllib.loads((root / "pyproject.toml").read_text())
dependencies = {
    re.split(r"[<>=!~ ;\[]", d, maxsplit=1)[0]
    for d in pyproject["project"]["dependencies"]
} - {"jupyterlab"}

readme = (root / "README.md").read_text()
listed = set(re.findall(r"^\| \[([a-z0-9-]+)\]\(", readme, flags=re.MULTILINE))

if dependencies != listed:
    print("The README's table and pyproject.toml's dependencies differ:")
    print("  only in pyproject.toml:", sorted(dependencies - listed))
    print("  only in the README:", sorted(listed - dependencies))
    sys.exit(1)
print("The README lists the", len(listed), "extensions.")
