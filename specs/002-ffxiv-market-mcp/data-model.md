# Data Model: FFXIV Market MCP Core

## Entities

### Item
- `id`: int (XIVAPI Item ID)
- `name`: str (Resolved Item Name)
- `icon`: str (Icon URL)

### MarketData (Universalis)
- `minPrice`: int (Lowest current listing)
- `averagePrice`: float (NQ/HQ weighted average)
- `listings`: List[Listing]
- `lastUploadTime`: datetime (Timestamp from Universalis)

### Listing
- `price`: int
- `quantity`: int
- `world`: str
- `hq`: bool

### FlipCandidate
- `item_name`: str
- `min_price`: int
- `avg_sale_price`: float
- `margin_percent`: float
