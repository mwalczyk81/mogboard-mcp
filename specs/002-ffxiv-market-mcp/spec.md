# Feature Specification: FFXIV Market MCP Core

**Feature Branch**: `feature/002-ffxiv-market-mcp`  
**Created**: 2026-04-19  
**Status**: Draft  
**Input**: User description: "Project: mogboard-mcp Purpose: A Python MCP server that gives AI assistants natural language access to FFXIV market board data. Tools: get_item_price, get_price_history, get_cheapest_world, get_tax_rates, find_flips. APIs: Universalis, XIVAPI v2."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Natural Language Market Queries (Priority: P1)

As an AI assistant user, I want to ask "What is the price of Iron Ore on Hyperion?" and receive a clear, human-readable summary of current prices without needing to look up IDs.

**Why this priority**: Core value proposition. This is the primary way users will interact with the MCP server.

**Independent Test**: Can be tested by asking a tool-enabled agent for the price of a specific item and verifying it calls `get_item_price` and presents the result correctly.

**Acceptance Scenarios**:

1. **Given** a valid item name and world, **When** `get_item_price` is called, **Then** it resolves the ID via XIVAPI and returns average price, lowest listing, and a timestamp.
2. **Given** a misspelled item name, **When** the tool is called, **Then** XIVAPI search fails and a clear "Item not found" error is returned.

---

### User Story 2 - Cross-World Price Comparison (Priority: P2)

As a trader, I want to find the cheapest world on my Data Center to buy a high-value item so I can save gil.

**Why this priority**: High value for "power users" and market flippers. Leverages the multi-world capabilities of Universalis.

**Independent Test**: Call `get_cheapest_world` for a specific item and verify it returns a sorted list of worlds on the Primal DC.

**Acceptance Scenarios**:

1. **Given** a high-value item name, **When** `get_cheapest_world` is called, **Then** it queries all Primal worlds and sorts them by lowest listing price.

---

### User Story 3 - Identifying Profit Opportunities (Priority: P3)

As a market flipper, I want the system to suggest items that are currently undervalued relative to their recent sale history so I can make a profit.

**Why this priority**: Advanced functionality that provides unique "agentic" value by processing data into actionable insights.

**Independent Test**: Call `find_flips` and verify it returns items matching the >20% margin criteria.

**Acceptance Scenarios**:

1. **Given** a list of items in `data/flip_items.json`, **When** `find_flips` is called, **Then** it calculates margins based on current listings vs. recent sales and returns the best opportunities.

---

### Edge Cases

- **XIVAPI Rate Limits**: The server must handle 429 errors from XIVAPI gracefully by using the local cache or returning a retry message.
- **Empty Worlds**: If a world has no listings for an item, Universalis might return an empty list; the tool must handle this without crashing.
- **Ambiguous Names**: If a search term returns multiple items, the system should ideally pick the best match or report the ambiguity.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST implement five core MCP tools: `get_item_price`, `get_price_history`, `get_cheapest_world`, `get_tax_rates`, and `find_flips`.
- **FR-002**: System MUST resolve item names to IDs using XIVAPI v2 search.
- **FR-003**: System MUST cache name-to-ID resolutions in memory to minimize API calls.
- **FR-004**: System MUST use the Primal Data Center as the default context for cross-world queries.
- **FR-005**: System MUST load flip candidates from a local `data/flip_items.json` file.
- **FR-006**: System MUST respect the `XIVAPI_KEY` environment variable for authenticated search requests.

### Key Entities

- **Item**: Represents an FFXIV item with an ID, Name, and optional metadata.
- **MarketData**: Current state of the market for an item (listings, average price, etc.).
- **PriceHistory**: Historical sale data (price, quantity, buyer, timestamp).
- **FlipOpportunity**: A calculated entity comparing current lowest price to historical average.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All tools return valid data in under 5 seconds for single-item queries.
- **SC-002**: `get_cheapest_world` correctly identifies the lowest price across 7 Primal worlds.
- **SC-003**: 100% of tool inputs use natural language strings (names/worlds) instead of IDs.

## Assumptions

- **XIVAPI Key**: Users have a valid XIVAPI key for best performance/limits.
- **Data Center**: The default focus is the Primal Data Center (Behemoth, Exodus, Famfrit, Hyperion, Lamia, Leviathan, Ultros).
- **Python Environment**: The project will be managed using `uv` and run via `fastmcp`.
