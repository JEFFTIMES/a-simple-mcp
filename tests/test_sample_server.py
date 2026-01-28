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


def test_add_and_greeting_and_prompt():
    root = Path(__file__).resolve().parents[1]
    module = _load_module(
        "sample_server",
        root / "src" / "sample-server.py",
    )

    assert module.add(2, 3) == 5
    assert module.get_greeting("Jeff") == "Hello, Jeff!"

    prompt = module.greet_user("Jeff", style="formal")
    assert "formal" in prompt.lower()
    assert "Jeff" in prompt
