---
name: uv-workflow
description: "Use uv to manage Python projects: setup, dependency groups, lockfiles, virtual environments, Python versions, CI, and project-safe execution with uv run."
---

# Python Development with uv

Use `uv` as the default package, environment, lockfile, and Python-version workflow for Python projects. Prefer the project's local instructions first.

## Rule Fence

- Run project Python and project-aware tools through `uv run`, not bare `python`, `pytest`, `ruff`, or similar commands.
- Use `uvx <tool>` only for standalone tools that do not need project imports, project plugins, or project dependencies; never use `uvx pytest`.
- Make dependency and lockfile changes through `uv add`, `uv remove`, or `uv lock`; do not manually edit `uv.lock`.
- Do not mix uv with `pip install`, Poetry, Pipenv, or Conda in the same project environment unless the project explicitly requires it.
- Commit `pyproject.toml`, `uv.lock`, and `.python-version` when present.
- Do not commit `.venv/`, package caches, generated media, models, transcripts, or other large artifacts.
- Use `uv sync` to reproduce an existing project environment from the lockfile.
- Do not treat `--no-sync`, `--no-managed-python`, or custom cache settings as default uv practice.

## Defaults

Prefer plain `uv run` commands unless the project has explicit local policy requiring extra flags:

```bash
uv run python <module-or-script> ...
uv run pytest
uv run ruff check .
```

Use extra flags such as `--no-sync`, `--no-managed-python`, or a local cache directory only when they are required by the project, CI environment, or user request.

## Command Decisions

- Project shape: use `uv init` for an app, `uv init <name>` for a new directory, `uv init --package` for an installable package, and `uv init --lib` for a library.
- Dependencies: use `uv add <package>` for runtime deps, `uv add -d <package>` for dev deps, `uv add --group <name> <package>` for named groups, and `uv remove <package>` to remove deps.
- Updates: use `uv lock --upgrade-package <package>` for focused updates; use `uv lock --upgrade` only when intentionally updating the full graph.
- Environment: use `uv sync` to reproduce the lockfile, `uv sync --all-groups` when every group is needed, `uv sync --group <name>` for one group, and `uv sync --frozen` when the lockfile must not change.
- Python version: use `uv python pin <version>` to record the project version; use `uv python install <version>` only when uv-managed Python installation is wanted.

## Workflow Paths

- New project: choose project shape, add runtime deps, add dev tools, then verify with `uv run`.
- Existing project: run `uv sync`, include optional groups only when needed, then run project commands through `uv run`.
- Dependency changes: use `uv add` or `uv remove`, prefer dependency groups for non-runtime concerns, update lockfile through uv, then run `uv sync`.
- CI: use `uv sync --frozen`, add `--all-groups` only when the job needs every group, then run checks with `uv run <tool>`.
- Troubleshooting: recreate `.venv/` before deleting `uv.lock`; delete `uv.lock` only when intentionally re-resolving the full dependency graph.
