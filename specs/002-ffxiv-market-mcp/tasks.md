# Tasks: FFXIV Market MCP Core

**Input**: Design documents from `/specs/002-ffxiv-market-mcp/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Initialize Python project with `uv init`
- [ ] T002 Configure `pyproject.toml` with `fastmcp` and `httpx` dependencies and script entry point
- [ ] T003 [P] Create directory structure `data/` at repository root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [ ] T004 Implement `src/mogboard_mcp/config.py` with environment variable management (DEFAULT_WORLD, DEFAULT_DC, XIVAPI_KEY)
- [ ] T005 Implement `src/mogboard_mcp/universalis.py` async client for market data and history
- [ ] T006 Implement `src/mogboard_mcp/item_resolver.py` with XIVAPI search and memory cache (Principle III & IV)
- [ ] T007 [P] Create `data/flip_items.json` at repository root with 30 candidate items (mats, housing, glamour)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Retrieve Prices by Exact Name (Priority: P1) 🎯 MVP

**Goal**: Implement core price retrieval tools for natural language queries

**Independent Test**: Run `uv run mogboard-mcp` and call `get_item_price(item_name="Iron Ore")`

### Implementation for User Story 1

- [ ] T008 [US1] Implement `get_item_price` tool in `src/mogboard_mcp/server.py` (resolves name, fetches Universalis, returns summary)
- [ ] T009 [US1] Implement `get_price_history` tool in `src/mogboard_mcp/server.py` (returns last 10 sales)
- [ ] T010 [US1] Ensure all responses include clear "last updated" timestamps (Principle II)
- [ ] T011 [US1] Add robust error handling for "Item not found" or API errors

**Checkpoint**: MVP Ready - Basic market price retrieval is functional

---

## Phase 4: User Story 2 - Cross-World Price Comparison (Priority: P2)

**Goal**: Enable cross-world trading and tax awareness on the Primal DC

**Independent Test**: Call `get_cheapest_world(item_name="Exarchic Mail of Fending")` and verify parallel world queries

### Implementation for User Story 2

- [ ] T012 [US2] Implement `get_cheapest_world` tool using `asyncio.gather` for parallel fetching across 7 Primal worlds
- [ ] T013 [US2] Implement `get_tax_rates` tool for market board city-state tax retrieval
- [ ] T014 [US2] Ensure results are sorted by lowest listing price (Principle II)

**Checkpoint**: Cross-world trading capabilities functional

---

## Phase 5: User Story 3 - Identifying Profit Opportunities (Priority: P3)

**Goal**: Provide actionable flip opportunities based on recent market trends

**Independent Test**: Call `find_flips()` and verify results match >20% margin criteria

### Implementation for User Story 3

- [ ] T015 [US3] Implement `find_flips` tool with batch fetching of items from `data/flip_items.json` at repository root
- [ ] T016 [US3] Implement margin calculation logic: `(avg sale - lowest listing) / lowest listing > 20%`
- [ ] T017 [US3] Sort flip results by margin descending

**Checkpoint**: Advanced market analysis tool functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and documentation

- [ ] T018 Create comprehensive `README.md` with tool descriptions and environment setup
- [ ] T019 Final code cleanup and verification of Principle V (Minimal dependencies)
- [ ] T020 Run `quickstart.md` validation (if created) or manual E2E tool tests

---

## Dependencies & Execution Order

- **Foundational (Phase 2)**: BLOCKS all user stories. Must implement `item_resolver` first to support natural language tools.
- **User Story 1 (P1)**: Highest priority - validates the entire end-to-end stack.
- **User Story 2 & 3**: Can be implemented in parallel once Phase 2 is complete.
- **Phase 6**: Final wrap-up.
