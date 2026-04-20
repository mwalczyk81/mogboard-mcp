from pathlib import Path
import json
import time
import httpx
from typing import Dict

ITEMS_URL = "https://raw.githubusercontent.com/ffxiv-teamcraft/ffxiv-teamcraft/master/libs/data/src/lib/json/items.json"
CACHE_PATH = Path(__file__).parent.parent.parent / "data" / "items.json"
CACHE_MAX_AGE_SECONDS = 86400  # 24 hours

# Module-level dict for in-process caching (avoids re-parsing JSON)
_NAME_TO_ID: Dict[str, int] = {}


async def _download_items():
    """Download fresh item data from Teamcraft GitHub."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(ITEMS_URL)
        response.raise_for_status()
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        CACHE_PATH.write_text(response.text, encoding="utf-8")


async def _ensure_items_loaded():
    """Ensure the item data is downloaded and loaded into memory."""
    global _NAME_TO_ID
    
    # Download if missing or older than 24 hours
    needs_download = (
        not CACHE_PATH.exists() or
        (time.time() - CACHE_PATH.stat().st_mtime) > CACHE_MAX_AGE_SECONDS
    )
    
    if needs_download:
        await _download_items()
        # Reset memory cache if we downloaded a fresh file
        _NAME_TO_ID = {}

    if not _NAME_TO_ID:
        raw = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        for item_id, names in raw.items():
            en_name = names.get("en", "")
            if en_name:
                _NAME_TO_ID[en_name.lower()] = int(item_id)


async def resolve_item_id(name: str) -> int:
    """
    Resolves an item name to its FFXIV ID using a local cache.
    Automatically downloads and updates data every 24 hours.
    Raises ValueError if item not found.
    """
    await _ensure_items_loaded()
    
    result = _NAME_TO_ID.get(name.lower().strip())
    if result is None:
        raise ValueError(f"Item not found: {name}")
    
    return result
