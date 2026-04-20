# Research: FFXIV Market MCP Core

## DECISION: XIVAPI v2 Search Pattern
- **Decision**: Use `https://v2.xivapi.com/api/1/search?string={name}&sheets=Item`
- **Rationale**: Direct search for item names with limited sheets for performance.
- **Alternatives**: Using the old v1 API was considered but rejected for v2's improved performance and modern structure.

## DECISION: Universalis Data Model
- **Decision**: Map raw Universalis JSON to typed Python dictionaries or Pydantic models (if needed for validation, though we aim for minimal dependencies).
- **Rationale**: Universalis provides a rich set of data; we must extract `minPrice`, `listings`, `recentHistory`, and `lastUploadTime`.

## DECISION: Parallel Fetching for `get_cheapest_world`
- **Decision**: Use `asyncio.gather` with a single `httpx.AsyncClient` session.
- **Rationale**: Fetching prices across 7 worlds sequentially would be too slow (>10s). Parallel fetching reduces this to ~2s.

## DECISION: Flip Calculation
- **Decision**: `(averagePrice - minPrice) / minPrice > 0.20`
- **Rationale**: Standard flipping metric. High margin compensates for market fees and price fluctuations.
