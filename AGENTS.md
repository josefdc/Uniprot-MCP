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

## Style, Testing, and Quality Gates
Adhere to PEP 8 (four spaces, snake_case) and keep public APIs typed. Centralize lint/format/type configuration in `pyproject.toml`, reference those sections in the README, and add Ruff/Mypy badges only after the commands succeed in CI. Organize tests as unit vs integration; capture UniProt calls with `vcrpy` and describe cassette refresh steps in the README. Target ≥85 % coverage once the server lands.

## Collaboration Workflow
Use Conventional Commit prefixes while history is short (`feat:`, `fix:`, `chore:`). PR descriptions must include: summary, README impact, validation commands, and open questions tied to the design milestones. Rebase on `main` before requesting review. Until CI exists, paste the exact `uv` commands you ran into the PR checklist to maintain traceability.
