# AGENTS.md

Instructions for coding agents and contributors.

## What this is

`jupyterlab-r`, a Python metapackage: no code, only dependencies on the
JupyterLab extensions of r-jupyter. Its R counterpart is the R package
[jupyter](https://github.com/r-jupyter/jupyter). Design:
[r-jupyter/roadmap#15](https://github.com/r-jupyter/roadmap/issues/15).

## Build and check

```sh
python -m build
twine check dist/*
```

## Invariants

- No code: only `pyproject.toml`'s dependencies. A feature belongs in its
  extension.
- An extension joins when it is released, and the R package `jupyter`
  checks it (its feature is declared there or in its R package).
- The dependencies in `pyproject.toml` and the README's table change
  together. CI checks it.
- The same name, `jupyterlab-r`, on PyPI and conda-forge.
