import httpx
from typing import Dict, Any, Optional

UNIVERSALIS_BASE_URL = "https://universalis.app/api/v2"

async def get_market_data(world_or_dc: str, item_id: int) -> Dict[str, Any]:
    """Fetch current market data for an item on a world or DC."""
    async with httpx.AsyncClient() as client:
        url = f"{UNIVERSALIS_BASE_URL}/{world_or_dc}/{item_id}"
        response = await client.get(url)
        response.raise_for_status()
        return response.json()

async def get_market_history(world_or_dc: str, item_id: int) -> Dict[str, Any]:
    """Fetch recent sale history for an item on a world or DC."""
    async with httpx.AsyncClient() as client:
        url = f"{UNIVERSALIS_BASE_URL}/history/{world_or_dc}/{item_id}"
        response = await client.get(url)
        response.raise_for_status()
        return response.json()

async def get_tax_rates(world: str) -> Dict[str, Any]:
    """Fetch market tax rates for a specific world."""
    async with httpx.AsyncClient() as client:
        url = f"{UNIVERSALIS_BASE_URL}/tax-rates"
        params = {"world": world}
        response = await client.get(url, params=params)
        response.raise_for_status()
        return response.json()
