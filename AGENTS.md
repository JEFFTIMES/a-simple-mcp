# Repository Guidelines

## Project Structure & Module Organization
This repo is a small, script-first MCP demo. Python files live under `src/`.
Key entry points:
- `src/sample-server.py`: streamable-http MCP server demo.
- `src/stdio-mcp-server.py`: stdio MCP server demo.
- `src/stdio-mcp-client.py`: stdio client demo.
- `src/http-client.py`: streamable-http client demo.
- `src/main.py`: minimal placeholder.

Tests live under `tests/`.

If you add modules, prefer a `src/mcp_python_sdk/` package and keep tests in `tests/`.

## Build, Test, and Development Commands
There is no build step today. Use Python 3.13 (see `.python-version`). Common commands:
- `python src/sample-server.py` — run the HTTP MCP server on `localhost:8080`.
- `python src/http-client.py` — call the HTTP server and exercise tools/resources/prompts.
- `python src/stdio-mcp-server.py` — run the stdio MCP server (avoid printing to stdout).
- `python src/stdio-mcp-client.py` — call the stdio server tool demo.
- `pytest` — run the test suite.

If you use `uv`, a simple setup is `uv venv` then `uv run python src/sample-server.py`.

## Coding Style & Naming Conventions
- Indentation: 4 spaces (PEP 8).
- Naming: `snake_case` for functions/vars, `PascalCase` for classes, `UPPER_SNAKE_CASE` for constants.
- Keep scripts small and focused; prefer explicit types for public APIs.
- No formatter or linter is configured yet. If you add one, document it here.

## Testing Guidelines
Testing uses `pytest`. Tests live under `tests/` and follow `test_*.py` naming.
Run all tests with `pytest`.

## Commit & Pull Request Guidelines
The repository has no commits yet, so there is no established commit message convention. If you start history, use clear, imperative summaries (e.g., `Add stdio client demo`).
Pull requests should include:
- A short description of the change and why it’s needed.
- A note on how to run or verify the change (commands or steps).

## Security & Configuration Tips
- Do not log secrets or API keys.
- For stdio servers, avoid printing to stdout; use stderr for debugging when needed.
