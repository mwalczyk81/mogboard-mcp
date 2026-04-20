# MCP Tool Contracts: FFXIV Market MCP Core

## get_item_price
- **Input**: `item_name: str`, `world: Optional[str] = "Hyperion"`
- **Output**: JSON string containing lowest price, average price, and timestamp.

## get_price_history
- **Input**: `item_name: str`, `world: Optional[str] = "Hyperion"`
- **Output**: JSON string with last 10 sales.

## get_cheapest_world
- **Input**: `item_name: str`
- **Output**: List of worlds in the Primal DC sorted by lowest listing price.

## get_tax_rates
- **Input**: `world: Optional[str] = "Hyperion"`
- **Output**: Tax rates for all city-states.

## find_flips
- **Input**: `max_items: int = 20`
- **Output**: Sorted list of profit opportunities based on `data/flip_items.json`.
