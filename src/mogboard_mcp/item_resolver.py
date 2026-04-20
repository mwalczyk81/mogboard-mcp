import httpx
from typing import Dict

# Module-level cache for name-to-ID resolution
_ID_CACHE: Dict[str, int] = {}

XIVAPI_SEARCH_URL = "https://xivapi.com/search"


async def resolve_item_id(name: str) -> int:
    """
    Resolves an item name to its XIVAPI ID using the v1 search endpoint.
    Uses memory cache to avoid redundant API calls.
    Raises ValueError if item not found.
    """
    normalized_name = name.lower().strip()

    if normalized_name in _ID_CACHE:
        return _ID_CACHE[normalized_name]

    async with httpx.AsyncClient() as client:
        params = {
            "string": name,
            "indexes": "Item",
            "columns": "ID,Name"
        }

        response = await client.get(XIVAPI_SEARCH_URL, params=params)
        response.raise_for_status()
        data = response.json()

        results = data.get("Results", [])
        if not results:
            raise ValueError(f"Item not found: {name}")

        # Extract ID from the first result (v1 uses uppercase ID)
        item_id = results[0]["ID"]
        _ID_CACHE[normalized_name] = item_id
        return item_id

