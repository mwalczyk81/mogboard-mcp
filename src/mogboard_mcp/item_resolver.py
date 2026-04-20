import httpx
from typing import Dict, Optional
from .config import XIVAPI_KEY

# Module-level cache for name-to-ID resolution
_ID_CACHE: Dict[str, int] = {}

XIVAPI_SEARCH_URL = "https://v2.xivapi.com/api/1/search"

async def resolve_item_id(name: str) -> int:
    """
    Resolves an item name to its XIVAPI ID.
    Uses memory cache to avoid redundant API calls.
    Raises ValueError if item not found.

    Note: XIVAPI_KEY is optional for v2 and can be used for higher rate limits.
    """
    normalized_name = name.lower().strip()
    
    if normalized_name in _ID_CACHE:
        return _ID_CACHE[normalized_name]
    
    async with httpx.AsyncClient() as client:
        params = {
            "string": name,
            "sheets": "Item"
        }
        headers = {}
        if XIVAPI_KEY:
            headers["x-api-key"] = XIVAPI_KEY
            
        response = await client.get(XIVAPI_SEARCH_URL, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        results = data.get("results", [])
        if not results:
            raise ValueError(f"Item not found: {name}")
            
        # Extract ID from the first result
        item_id = results[0]["row_id"]
        _ID_CACHE[normalized_name] = item_id
        return item_id
