import asyncio
import json
from pathlib import Path
from datetime import datetime
from typing import Optional
from fastmcp import FastMCP

from .config import DEFAULT_WORLD, DEFAULT_DC, PRIMAL_WORLDS
from .item_resolver import resolve_item_id
from .universalis import get_market_data, get_market_history, get_tax_rates as fetch_tax_rates

mcp = FastMCP("mogboard-mcp")

def format_timestamp(ts_ms: int) -> str:
    """Convert millisecond timestamp to human readable string."""
    return datetime.fromtimestamp(ts_ms / 1000).strftime('%Y-%m-%d %H:%M:%S')

@mcp.tool()
async def get_item_price(item_name: str, world: Optional[str] = None) -> str:
    """
    Retrieve current market prices for a specific item by name.
    
    Args:
        item_name: The name of the item to look up.
        world: The FFXIV world name (defaults to Hyperion).
    """
    target_world = world or DEFAULT_WORLD
    try:
        item_id = await resolve_item_id(item_name)
        data = await get_market_data(target_world, item_id)
        
        listings = data.get("listings", [])
        listings_count = len(listings)
        
        if listings_count == 0:
            last_updated_raw = data.get("lastUploadTime", 0)
            try:
                last_updated = format_timestamp(last_updated_raw) if last_updated_raw else "Unknown"
            except Exception:
                last_updated = "Unknown"
            return json.dumps({
                "item": item_name,
                "world": target_world,
                "status": "No active listings",
                "last_updated": last_updated
            }, indent=2)
            
        min_price = data.get("minPrice", 0)
        avg_price = data.get("averagePrice", 0)
        last_updated_raw = data.get("lastUploadTime", 0)
        try:
            last_updated = format_timestamp(last_updated_raw) if last_updated_raw else "Unknown"
        except Exception:
            last_updated = "Unknown"
        
        result = {
            "item": item_name,
            "world": target_world,
            "lowest_price": min_price,
            "average_price": round(avg_price, 2),
            "listings_count": listings_count,
            "last_updated": last_updated
        }
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"Error ({type(e).__name__}): {str(e)}"

@mcp.tool()
async def get_price_history(item_name: str, world: Optional[str] = None) -> str:
    """
    Retrieve recent sale history for a specific item by name.
    
    Args:
        item_name: The name of the item to look up.
        world: The FFXIV world name (defaults to Hyperion).
    """
    target_world = world or DEFAULT_WORLD
    try:
        item_id = await resolve_item_id(item_name)
        data = await get_market_history(target_world, item_id)
        
        history = data.get("entries", [])[:10]
        formatted_history = []
        
        for entry in history:
            ts_raw = entry.get("timestamp", 0) * 1000
            try:
                ts_formatted = format_timestamp(ts_raw) if ts_raw else "Unknown"
            except Exception:
                ts_formatted = "Unknown"
            formatted_history.append({
                "price": entry.get("pricePerUnit"),
                "quantity": entry.get("quantity"),
                "buyer": entry.get("buyerName"),
                "timestamp": ts_formatted
            })
            
        result = {
            "item": item_name,
            "world": target_world,
            "recent_sales": formatted_history
        }
        return json.dumps(result, indent=2)
    except Exception as e:
        return f"Error ({type(e).__name__}): {str(e)}"

@mcp.tool()
async def get_cheapest_world(item_name: str) -> str:
    """
    Find the cheapest world for an item across the entire Primal Data Center.
    
    Args:
        item_name: The name of the item to look up.
    """
    try:
        item_id = await resolve_item_id(item_name)
        
        async def fetch_world_price(world: str):
            try:
                data = await get_market_data(world, item_id)
                min_price = data.get("minPrice", 0)
                # Treat 0 as no listings (inf)
                if min_price == 0:
                    min_price = float('inf')
                
                ts_raw = data.get("lastUploadTime", 0)
                try:
                    ts_formatted = format_timestamp(ts_raw) if ts_raw else "Unknown"
                except Exception:
                    ts_formatted = "Unknown"
                    
                return {
                    "world": world,
                    "lowest_price": min_price,
                    "last_updated": ts_formatted
                }
            except Exception:
                # Silently fail for individual worlds to allow partial DC results
                return {"world": world, "lowest_price": float('inf'), "last_updated": "N/A"}

        results = await asyncio.gather(*(fetch_world_price(w) for w in PRIMAL_WORLDS))
        
        # Sort by price ascending
        sorted_results = sorted(results, key=lambda x: x["lowest_price"])
        
        # Clean up inf for JSON
        for r in sorted_results:
            if r["lowest_price"] == float('inf'):
                r["lowest_price"] = "N/A"
                
        return json.dumps({
            "item": item_name,
            "dc": DEFAULT_DC,
            "cheapest_worlds": sorted_results
        }, indent=2)
    except Exception as e:
        return f"Error ({type(e).__name__}): {str(e)}"

@mcp.tool()
async def get_tax_rates(world: Optional[str] = None) -> str:
    """
    Retrieve market tax rates for a specific world.
    
    Args:
        world: The FFXIV world name (defaults to Hyperion).
    """
    target_world = world or DEFAULT_WORLD
    try:
        data = await fetch_tax_rates(target_world)
        return json.dumps({
            "world": target_world,
            "tax_rates": data
        }, indent=2)
    except Exception as e:
        return f"Error ({type(e).__name__}): {str(e)}"

@mcp.tool()
async def find_flips(max_items: int = 20) -> str:
    """
    Identify profitable flip opportunities on the default world (Hyperion).
    Looks for items where (average sale price - lowest listing) / lowest listing > 20%.
    
    Args:
        max_items: Maximum number of flip candidates to return.
    """
    try:
        # Load flip candidates
        data_path = Path(__file__).parent.parent.parent / "data" / "flip_items.json"
        with open(data_path, 'r') as f:
            candidates = json.load(f)
            
        async def analyze_flip(item_name: str):
            try:
                item_id = await resolve_item_id(item_name)
                # Fetch current data and history
                data = await get_market_data(DEFAULT_WORLD, item_id)
                history = await get_market_history(DEFAULT_WORLD, item_id)
                
                lowest_price = data.get("minPrice", 0)
                if lowest_price == 0:
                    return None
                    
                # Calculate average sale price from history
                entries = history.get("entries", [])
                if not entries:
                    return None
                    
                avg_sale = sum(e.get("pricePerUnit", 0) for e in entries) / len(entries)
                
                margin = (avg_sale - lowest_price) / lowest_price
                
                if margin > 0.20:
                    ts_raw = data.get("lastUploadTime", 0)
                    try:
                        ts_formatted = format_timestamp(ts_raw) if ts_raw else "Unknown"
                    except Exception:
                        ts_formatted = "Unknown"
                    return {
                        "item": item_name,
                        "lowest_listing": lowest_price,
                        "avg_sale_price": round(avg_sale, 2),
                        "margin_percent": round(margin * 100, 2),
                        "last_updated": ts_formatted
                    }
                return None
            except Exception:
                # Silently fail for individual items in batch processing
                return None

        # Fetch in batches to avoid overwhelming APIs
        all_flips = await asyncio.gather(*(analyze_flip(name) for name in candidates))
        
        # Filter and sort
        valid_flips = [f for f in all_flips if f is not None]
        sorted_flips = sorted(valid_flips, key=lambda x: x["margin_percent"], reverse=True)
        
        return json.dumps({
            "world": DEFAULT_WORLD,
            "flips_found": len(sorted_flips),
            "results": sorted_flips[:max_items]
        }, indent=2)
    except Exception as e:
        return f"Error ({type(e).__name__}): {str(e)}"

def main():
    mcp.run()

if __name__ == "__main__":
    main()
