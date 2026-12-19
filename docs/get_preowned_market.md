## get_preowned_market

Pre-owned jet market

Business jets changing hands on the US registry. Without a model: the market-wide count for 12 months, the last 12 months by month and the most-traded models. With a model: its turnover, ownership length, buyer types and monthly transfers. Use for "pre-owned trends", "how is the Phenom 300 market" or "most traded jets this year". Counts, not prices.

Plan requirement: free

- model (string, optional) Model id or name; omit for the whole market.

- category (string, optional) Size class for the most-traded list.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "category": "Light"
}
```

[Connection guide](https://www.pjlist.com/mcp)
