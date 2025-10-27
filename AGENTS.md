# Repository Guidelines

## README First
`README.md` is the single source of truth for newcomers. Rewrite the current inherited SDK README into a concise UniProt MCP guide before shipping code. Cover: project summary, quickstart (`uv run mcp dev src/uniprot_mcp/server.py`), transport options (stdio + streamable HTTP), UniProt attribution, and the exact `uv` commands you expect contributors to run. Whenever you land a feature or restructure directories, update the README in the same PR and keep a short “Next steps” list that mirrors the [design doc](https://example.com/designs/uniprot-mcp-server) and implementation milestones (M0–M4).

## Project Scaffold
The repo is empty aside from `main.py`/`pyproject.toml`. Follow the Solution 1 plan: create `src/uniprot_mcp/` with `server.py`, `http_app.py`, `prompts.py`, plus `adapters/` and `models/` subpackages. Mirror that tree under `tests/` (e.g., `tests/unit/test_parsers.py`). Any generated fixtures or VCR cassettes belong in `tests/fixtures/`. Document this layout in the README so new agents know where MCP tools, resources, and prompts live.

## UV Workflow
Standardize on `uv 0.9.x`. Core commands that must appear (and stay current) in the README:
* `uv add "mcp[cli]" httpx pydantic tenacity`
* `uv add --dev pytest pytest-asyncio vcrpy`
* `uv tool install ruff` and `uv tool install mypy`
* `uv run pytest -q`, `uv tool run ruff check .`, `uv tool run mypy src`
* `uv run python -m uvicorn uniprot_mcp.http_app:app --reload`
If you add Make/Just wrappers, keep the underlying `uv` invocation documented alongside them.

# uv

> uv is an extremely fast Python package and project manager, written in Rust.

You can use uv to install Python dependencies, run scripts, manage virtual environments,
build and publish packages, and even install Python itself. uv is capable of replacing
`pip`, `pip-tools`, `pipx`, `poetry`, `pyenv`, `twine`, `virtualenv`, and more.

uv includes both a pip-compatible CLI (prepend `uv` to a pip command, e.g., `uv pip install ruff`)
and a first-class project interface (e.g., `uv add ruff`) complete with lockfiles and
workspace support.


## Getting started

- [Features](https://docs.astral.sh/uv/getting-started/features/index.md)
- [First steps](https://docs.astral.sh/uv/getting-started/first-steps/index.md)
- [Installation](https://docs.astral.sh/uv/getting-started/installation/index.md)

## Guides

- [Installing Python](https://docs.astral.sh/uv/guides/install-python/index.md)
- [Publishing packages](https://docs.astral.sh/uv/guides/package/index.md)
- [Working on projects](https://docs.astral.sh/uv/guides/projects/index.md)
- [Running scripts](https://docs.astral.sh/uv/guides/scripts/index.md)
- [Using tools](https://docs.astral.sh/uv/guides/tools/index.md)

## Integrations

- [Alternative indexes](https://docs.astral.sh/uv/guides/integration/alternative-indexes/index.md)
- [AWS Lambda](https://docs.astral.sh/uv/guides/integration/aws-lambda/index.md)
- [Coiled](https://docs.astral.sh/uv/guides/integration/coiled/index.md)
- [Dependency bots](https://docs.astral.sh/uv/guides/integration/dependency-bots/index.md)
- [Docker](https://docs.astral.sh/uv/guides/integration/docker/index.md)
- [FastAPI](https://docs.astral.sh/uv/guides/integration/fastapi/index.md)
- [GitHub Actions](https://docs.astral.sh/uv/guides/integration/github/index.md)
- [GitLab CI/CD](https://docs.astral.sh/uv/guides/integration/gitlab/index.md)
- [Jupyter](https://docs.astral.sh/uv/guides/integration/jupyter/index.md)
- [marimo](https://docs.astral.sh/uv/guides/integration/marimo/index.md)
- [Pre-commit](https://docs.astral.sh/uv/guides/integration/pre-commit/index.md)
- [PyTorch](https://docs.astral.sh/uv/guides/integration/pytorch/index.md)

## Projects

- [Building distributions](https://docs.astral.sh/uv/concepts/projects/build/index.md)
- [Configuring projects](https://docs.astral.sh/uv/concepts/projects/config/index.md)
- [Managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/index.md)
- [Creating projects](https://docs.astral.sh/uv/concepts/projects/init/index.md)
- [Structure and files](https://docs.astral.sh/uv/concepts/projects/layout/index.md)
- [Running commands](https://docs.astral.sh/uv/concepts/projects/run/index.md)
- [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/index.md)
- [Using workspaces](https://docs.astral.sh/uv/concepts/projects/workspaces/index.md)

## Features

- [Build backend](https://docs.astral.sh/uv/concepts/build-backend/index.md)
- [Caching](https://docs.astral.sh/uv/concepts/cache/index.md)
- [Configuration files](https://docs.astral.sh/uv/concepts/configuration-files/index.md)
- [Package indexes](https://docs.astral.sh/uv/concepts/indexes/index.md)
- [Preview features](https://docs.astral.sh/uv/concepts/preview/index.md)
- [Python versions](https://docs.astral.sh/uv/concepts/python-versions/index.md)
- [Resolution](https://docs.astral.sh/uv/concepts/resolution/index.md)
- [Tools](https://docs.astral.sh/uv/concepts/tools/index.md)
- [Index](https://docs.astral.sh/uv/concepts/authentication/index.md)

## The pip interface

- [Compatibility with pip](https://docs.astral.sh/uv/pip/compatibility/index.md)
- [Locking environments](https://docs.astral.sh/uv/pip/compile/index.md)
- [Declaring dependencies](https://docs.astral.sh/uv/pip/dependencies/index.md)
- [Using environments](https://docs.astral.sh/uv/pip/environments/index.md)
- [Inspecting environments](https://docs.astral.sh/uv/pip/inspection/index.md)
- [Managing packages](https://docs.astral.sh/uv/pip/packages/index.md)

## Reference

- [Commands](https://docs.astral.sh/uv/reference/cli/index.md)
- [Environment variables](https://docs.astral.sh/uv/reference/environment/index.md)
- [Installer options](https://docs.astral.sh/uv/reference/installer/index.md)
- [Settings](https://docs.astral.sh/uv/reference/settings/index.md)


## Style, Testing, and Quality Gates
Adhere to PEP 8 (four spaces, snake_case) and keep public APIs typed. Centralize lint/format/type configuration in `pyproject.toml`, reference those sections in the README, and add Ruff/Mypy badges only after the commands succeed in CI. Organize tests as unit vs integration; capture UniProt calls with `vcrpy` and describe cassette refresh steps in the README. Target ≥85 % coverage once the server lands.

## Collaboration Workflow
Use Conventional Commit prefixes while history is short (`feat:`, `fix:`, `chore:`). PR descriptions must include: summary, README impact, validation commands, and open questions tied to the design milestones. Rebase on `main` before requesting review. Until CI exists, paste the exact `uv` commands you ran into the PR checklist to maintain traceability.
