from __future__ import annotations

import pytest

from uniprot_mcp import server
from uniprot_mcp.models.domain import MappingResult


@pytest.mark.asyncio
async def test_fetch_entry_tool_uses_parser(monkeypatch, load_fixture):
    payload = load_fixture("entry_reviewed.json")

    async def fake_load(accession: str, **_kwargs):  # pragma: no cover - trivial
        return payload

    monkeypatch.setattr(server, "_load_entry", fake_load)

    entry = await server.fetch_entry("P12345")

    assert entry.protein_name == "Tumor protein p53"
    assert entry.sequence and entry.sequence.length == 10


@pytest.mark.asyncio
async def test_fetch_entry_missing_returns_stub(monkeypatch):
    async def fake_load(accession: str, **_kwargs):
        return {}

    monkeypatch.setattr(server, "_load_entry", fake_load)

    entry = await server.fetch_entry("UNKNOWN")

    assert entry.accession == "UNKNOWN"
    assert entry.reviewed is False


@pytest.mark.asyncio
async def test_fetch_entry_respects_optional_arguments(monkeypatch, load_fixture):
    observed = {}

    async def fake_load(accession: str, *, fields=None, version=None):
        observed["fields"] = fields
        observed["version"] = version
        return load_fixture("entry_reviewed.json")

    monkeypatch.setattr(server, "_load_entry", fake_load)

    await server.fetch_entry("P12345", fields=["accession"], version="last")

    assert observed["fields"] == ["accession"]
    assert observed["version"] == "last"


@pytest.mark.asyncio
async def test_search_uniprot_tool(monkeypatch, load_fixture):
    payload = load_fixture("search_results.json")

    class DummyClient:
        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, tb):
            return False

    async def fake_search_json(
        _client,
        *,
        query: str,
        size: int,
        reviewed_only: bool,
        fields=None,
        sort=None,
        include_isoform=None,
    ):
        assert query == "kinase"
        assert size == 5
        assert reviewed_only is True
        assert fields == ["accession"]
        assert sort == "accession desc"
        assert include_isoform is True
        return payload

    monkeypatch.setattr(server, "new_client", lambda: DummyClient())
    monkeypatch.setattr(server, "search_json", fake_search_json)

    hits = await server.search_uniprot(
        "kinase",
        size=5,
        reviewed_only=True,
        fields=["accession"],
        sort="accession desc",
        include_isoform=True,
    )

    assert len(hits) == 2
    assert hits[0].accession == "P12345"


@pytest.mark.asyncio
async def test_map_ids_tool(monkeypatch, load_fixture):
    payload = load_fixture("mapping_result.json")

    async def fake_start(*args, **kwargs):
        return "job"

    async def fake_poll(job_id: str, *, ctx=None):
        assert job_id == "job"
        return payload

    monkeypatch.setattr(server, "start_id_mapping", fake_start)
    monkeypatch.setattr(server, "_poll_mapping_job", fake_poll)

    result = await server.map_ids("UniProtKB_AC-ID", "Ensembl", ["P12345", "Q00000"])

    assert isinstance(result, MappingResult)
    assert "P12345" in result.results
    assert result.results["NO_MATCH"] == []


@pytest.mark.asyncio
async def test_map_ids_tool_with_empty_ids():
    result = await server.map_ids("UniProtKB_AC-ID", "Ensembl", [])

    assert result.results == {}


@pytest.mark.asyncio
async def test_fetch_entry_invalid_accession_raises():
    with pytest.raises(ValueError):
        await server.fetch_entry("not-a-valid-accession")


@pytest.mark.asyncio
async def test_map_ids_failure_status(monkeypatch):
    async def fake_start(*args, **kwargs):
        return "job"

    async def fake_status(*args, **kwargs):
        return {"status": "FAILED"}

    async def fake_results(*args, **kwargs):
        return {}

    monkeypatch.setattr(server, "start_id_mapping", fake_start)
    monkeypatch.setattr(server, "get_mapping_status", fake_status)
    monkeypatch.setattr(server, "get_mapping_results", fake_results)

    with pytest.raises(server.UniProtClientError):
        await server.map_ids("UniProtKB_AC-ID", "Ensembl", ["P12345"])


@pytest.mark.asyncio
async def test_get_sequence_invalid_accession():
    with pytest.raises(ValueError):
        await server.get_sequence("invalid")
