from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def _load_module(name: str, path: Path):
    spec = spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load module spec for {path}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_parse_date_and_search_flights_defaults():
    root = Path(__file__).resolve().parents[1]
    module = _load_module(
        "stdio_mcp_server",
        root / "src" / "stdio-mcp-server.py",
    )

    parsed = module._parse_date("2026-02-10")
    assert parsed.isoformat() == "2026-02-10"

    results = module.search_flights(
        origin="yvr",
        destination="sfo",
        depart_date="2026-02-10",
    )
    assert isinstance(results, list)
    assert len(results) == 3
    assert results[0]["origin"] == "YVR"
    assert results[0]["destination"] == "SFO"


def test_search_flights_max_results_bounds():
    root = Path(__file__).resolve().parents[1]
    module = _load_module(
        "stdio_mcp_server_bounds",
        root / "src" / "stdio-mcp-server.py",
    )

    results = module.search_flights(
        origin="YVR",
        destination="SFO",
        depart_date="2026-02-10",
        max_results=1,
    )
    assert len(results) == 1

    results = module.search_flights(
        origin="YVR",
        destination="SFO",
        depart_date="2026-02-10",
        max_results=99,
    )
    assert len(results) == 3
