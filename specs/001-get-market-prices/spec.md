# Feature Specification: Get Market Prices

**Feature Branch**: `feature/001-get-market-prices`  
**Created**: 2026-04-19  
**Status**: Draft  
**Input**: User description: "Retrieve current market prices for a specific item by name using Universalis and XIVAPI."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Retrieve Prices by Exact Item Name (Priority: P1)

As a player, I want to see the current market prices for a specific item by typing its exact name so I can decide if it's a good time to buy or sell.

**Why this priority**: Core functionality of the MCP server. Without this, the tool provides no value.

**Independent Test**: Can be tested by calling the tool with "Iron Ore" and verifying that market data is returned from Universalis.

**Acceptance Scenarios**:

1. **Given** a valid item name "Iron Ore", **When** I request market prices, **Then** I receive the current lowest prices across the world/datacenter with an update timestamp.
2. **Given** an invalid item name "NonExistentItem123", **When** I request market prices, **Then** I receive a clear error message stating the item could not be found.

---

### User Story 2 - Automated Item ID Resolution (Priority: P2)

As a developer using an LLM agent, I want the agent to use natural language item names without needing to know internal ID numbers.

**Why this priority**: Align with Constitution Principle IV (Natural Language Interface). Reduces friction for LLM usage.

**Independent Test**: Provide a tool that resolves "Exarchic Mail of Fending" to its Universalis ID and then fetches prices.

**Acceptance Scenarios**:

1. **Given** a common item name, **When** the tool is called, **Then** the system internally resolves the ID using XIVAPI and fetches market data without asking the user for the ID.
2. **Given** a cached item name, **When** I request prices again, **Then** the system uses the cached ID to avoid an extra XIVAPI call.

---

### User Story 3 - Price History and Trends (Priority: P3)

As a market board enthusiast, I want to see recent price trends and historical data to predict future price movements.

**Why this priority**: Higher-level analysis that adds value but isn't required for the basic "current price" use case.

**Independent Test**: Request data for an item and verify the response includes "recent history" or "average price" metrics from Universalis.

**Acceptance Scenarios**:

1. **Given** a valid item, **When** I request price data, **Then** the response includes the last 5 sale prices and dates.

---

### Edge Cases

- **Rate Limiting**: What happens when XIVAPI or Universalis rate limits are hit? The system should return a "busy" or "retry later" message rather than crashing.
- **Multiple Matches**: If an item name matches multiple items (e.g., "Materia"), the system should ask for clarification or return the most likely match with a warning.
- **Stale Data**: If Universalis data is very old, the timestamp in the response must clearly indicate this to the user.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST resolve natural language item names to numeric IDs using XIVAPI.
- **FR-002**: System MUST retrieve current listing data (price, quantity, world) from Universalis.
- **FR-003**: System MUST include a "last updated" timestamp for all market data.
- **FR-004**: System MUST cache name-to-ID resolutions in memory to respect rate limits.
- **FR-005**: All output MUST be formatted for easy reading by an LLM agent.

### Key Entities

- **MarketListing**: Represents a single item listed on the market board (price, quantity, world, hq/nq).
- **ItemMetadata**: Represents the resolved item information (ID, Name, Icon).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Item name resolution and price retrieval completes in under 3 seconds (network permitting).
- **SC-002**: 100% of responses for found items include a timestamp.
- **SC-003**: Zero raw item IDs are required as input from the user.

## Assumptions

- Users will provide names in English (default XIVAPI setting).
- The server has outgoing internet access to reach `xivapi.com` and `universalis.app`.
- We will default to a specific Data Center (e.g., "Light" or "Aether") if none is specified, or fetch for all worlds by default.
