from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

_FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def load_fixture() -> Callable[[str], dict]:
    """Load a JSON fixture from the test fixtures directory."""

    def _load(name: str) -> dict:
        path = _FIXTURES / "uniprot" / name
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    return _load
