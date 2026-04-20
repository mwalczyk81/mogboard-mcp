# Implementation Plan: FFXIV Market MCP Core

**Branch**: `feature/002-ffxiv-market-mcp` | **Date**: 2026-04-19 | **Spec**: [specs/002-ffxiv-market-mcp/spec.md](spec.md)

## Summary
The `mogboard-mcp` server provides AI assistants with natural language access to FFXIV market data using the `FastMCP` framework. It implements five core tools (`get_item_price`, `get_price_history`, `get_cheapest_world`, `get_tax_rates`, `find_flips`) by integrating with the Universalis and XIVAPI v2 services.

## Technical Context
**Language/Version**: Python 3.10+  
**Primary Dependencies**: `fastmcp`, `httpx`, `uv`  
**Storage**: Memory cache for name-to-ID resolution  
**Testing**: `pytest` with `pytest-asyncio`  
**Target Platform**: Any environment supporting Python 3.10+  
**Project Type**: MCP Server (CLI entry point)  
**Performance Goals**: <5s response time for tool calls  
**Constraints**: Strict rate-limiting for Universalis and XIVAPI  

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Check | Status |
|-----------|-------|--------|
| I. Python-First | Using Python 3.10+, FastMCP, and uv? | ✅ |
| II. Market Data Integrity | Includes timestamps in responses? | ✅ |
| III. Rate-Limit Awareness | Memory cache and asyncio.gather used? | ✅ |
| IV. Natural Language Interface | Tools accept item names as strings? | ✅ |
| V. Minimal Dependency | Only httpx and FastMCP used? | ✅ |

## Project Structure
### Source Code
```text
src/mogboard_mcp/
├── __init__.py
├── config.py            # Configuration & env vars
├── item_resolver.py     # XIVAPI name-to-ID resolution (cached)
├── universalis.py       # Universalis API client
├── server.py            # FastMCP tool definitions
└── data/
    └── flip_items.json  # Target items for flipping
```

## Layered Implementation Order
1. **Project scaffold**: `pyproject.toml`, `src/mogboard_mcp/` package, and `entry point`.
2. **config.py**: Environment variables with fallbacks.
3. **universalis.py**: Async `httpx` client for Universalis.
4. **item_resolver.py**: XIVAPI search with module-level cache.
5. **server.py (get_item_price)**: End-to-end full stack validation.
6. **server.py (get_price_history)**: Historical data retrieval.
7. **server.py (get_cheapest_world)**: Parallel fetching via `asyncio.gather`.
8. **server.py (get_tax_rates)**: Market board tax retrieval.
9. **data/flip_items.json**: Curated list of flip candidates.
10. **server.py (find_flips)**: Batch processing and margin calculation.
11. **README**: Usage instructions and tool documentation.
