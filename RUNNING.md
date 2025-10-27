# Running UniProt MCP

This project uses [uv](https://docs.astral.sh/uv/) for everything—no `pip`, no `venv`. The commands below assume you have uv available on your `PATH`.

## Install dependencies

```bash
uv sync
```

or, if you prefer the explicit adds used in this repo:

```bash
uv add "mcp[cli]" httpx pydantic tenacity starlette uvicorn prometheus-client
uv add --dev pytest pytest-asyncio pytest-cov anyio[trio] vcrpy
uv tool install ruff
uv tool install mypy
```

## Run the stdio server

```bash
uv run uniprot-mcp
```

The inspector will list:
- `uniprot://uniprotkb/{accession}` and `uniprot://help/search`
- Tools: `fetch_entry`, `get_sequence`, `search_uniprot`, `map_ids`, `fetch_entry_flatfile`
- Prompt: “Summarize Protein”

Tool highlights (from the UniProt OpenAPI contract):
- `fetch_entry(accession, fields=None)` returns structured JSON for the current entry snapshot.
- `fetch_entry_flatfile(accession, version, format="txt")` returns historical flatfiles (`txt` or `fasta`).
- `get_sequence` asks UniProt only for sequence fields to reduce payload size.
- `search_uniprot(query, size<=500, reviewed_only=False, fields=None, sort=None, include_isoform=False)` mirrors the REST query parameters, including `includeIsoform` and server-side sorting.
- Set `UNIPROT_ENABLE_FIELDS=1` to request minimal UniProt field subsets (handy for tests or low-bandwidth clients).

## Streamable HTTP server

```bash
uv run uniprot-mcp-http --reload
```

Endpoints:
- Health check: `http://localhost:8000/healthz`
- MCP stream: `http://localhost:8000/mcp`
- Metrics: `http://localhost:8000/metrics`

Environment knobs:
- `MCP_CORS_ALLOW_ORIGINS="https://app.example.com,https://staging.example.com"`
- `MCP_CORS_ALLOW_METHODS="GET,POST,DELETE"` (defaults shown)
- `MCP_CORS_ALLOW_HEADERS` to restrict allowed request headers (defaults to `*`)
- `UNIPROT_LOG_LEVEL=debug` for verbose application logging
- `UNIPROT_LOG_FORMAT=json` for structured logs
- `UNIPROT_MAX_CONCURRENCY=4` to throttle outbound UniProt requests

The `CORSMiddleware` exposes `Mcp-Session-Id` so browser clients can resume sessions. Preflight OPTIONS requests and regular responses both include CORS headers. All responses append `X-Request-ID`; send this header from clients to correlate logs.

## Lint, type-check, and test

```bash
uv tool run ruff check .
uv tool run mypy src
uv run pytest --maxfail=1 --cov=uniprot_mcp --cov-report=term-missing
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
