# Running UniProt MCP (M1)

This project uses [uv](https://docs.astral.sh/uv/) for everything—no `pip`, no `venv`. The commands below assume you have uv available on your `PATH`.

## Install dependencies

```bash
uv sync
```

or, if you prefer the explicit adds used in this repo:

```bash
uv add "mcp[cli]" httpx pydantic tenacity
uv add --dev pytest pytest-asyncio vcrpy
uv tool install ruff
uv tool install mypy
```

## Run the stdio server

```bash
uv run mcp dev src/uniprot_mcp/server.py
```

The inspector will list:
- `uniprot://uniprotkb/{accession}` and `uniprot://help/search`
- Tools: `fetch_entry`, `get_sequence`, `search_uniprot`, `map_ids`
- Prompt: “Summarize Protein”

Tool highlights (from the UniProt OpenAPI contract):
- `fetch_entry(accession, fields=None, version=None)` supports optional field selection and historical versions.
- `get_sequence` asks UniProt only for sequence fields to reduce payload size.
- `search_uniprot(query, size<=500, reviewed_only=False, fields=None, sort=None, include_isoform=False)` mirrors the REST query parameters, including `includeIsoform` and server-side sorting.

## Lint, type-check, and test

```bash
uv tool run ruff check .
uv tool run mypy src
uv run pytest
```

## Project layout (M1)

```
src/uniprot_mcp/
  adapters/       # httpx + parsing helpers
  models/         # Pydantic domain models
  prompts.py      # MCP prompts registry
  server.py       # FastMCP stdio entry point
```

Fixtures used in tests live under `tests/fixtures/uniprot/`. Update them whenever the parsing contract changes.
