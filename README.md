# mogboard-mcp

A Python-based MCP (Model Context Protocol) server that provides FFXIV market board data to AI assistants. Use natural language to query prices, history, and find profit opportunities.

## Core Features

- **Natural Language Interface**: Search for items by name, never worry about raw item IDs.
- **Real-time Market Data**: Powered by Universalis and XIVAPI v2.
- **Cross-World Analysis**: Find the cheapest world on your Data Center (Primal by default).
- **Profit Discovery**: Automated flip opportunity detection.

## Prerequisites

- [Python 3.10+](https://www.python.org/)
- [uv](https://github.com/astral-sh/uv) package manager
- XIVAPI Key (Optional, but recommended for higher rate limits)

## Installation

1. Clone the repository.
2. Ensure you have `uv` installed.
3. Set your environment variables (optional):
   ```bash
   export XIVAPI_KEY="your_key_here"
   export DEFAULT_WORLD="Hyperion"
   ```

## Usage

Run the server directly using `uv`:

```bash
uv run mogboard-mcp
```

### Available Tools

1.  **get_item_price(item_name, world)**: Get current lowest price and average price.
2.  **get_price_history(item_name, world)**: See the last 10 sales for an item.
3.  **get_cheapest_world(item_name)**: Compares prices across all Primal worlds.
4.  **get_tax_rates(world)**: Check market tax rates for each city-state.
5.  **find_flips(max_items)**: Scans a curated list of items for profitable flipping opportunities on Hyperion.

## Configuration

The server uses the following defaults:
- **World**: Hyperion
- **Data Center**: Primal (Behemoth, Exodus, Famfrit, Hyperion, Lamia, Leviathan, Ultros)

## Principles

This project adheres to the `mogboard-mcp` Constitution:
- **Python-First**: Built with FastMCP and uv.
- **Integrity**: Always provides timestamps for market data.
- **Awareness**: Caches item IDs and uses parallel fetching to respect rate limits.
