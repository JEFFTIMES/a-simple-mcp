# mcp-python-sdk

Small, script-first MCP demos for stdio and streamable-http servers/clients.

## Requirements
- Python 3.13 (see `.python-version`)
- Dependencies via `uv` or pip

## Quick Start
```sh
uv sync
```

## Run the demos
```sh
python src/sample-server.py
python src/http-client.py

python src/stdio-mcp-server.py
python src/stdio-mcp-client.py
```

## Tests
```sh
pytest
```

## Project Layout
```
src/    # demo servers/clients
tests/  # pytest tests
```
