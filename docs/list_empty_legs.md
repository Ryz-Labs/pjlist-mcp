## list_empty_legs

Open empty legs

Empty-leg (one-way repositioning) flights open now, from operators' own sites: route, departure window, jet, seats and price where published. Filter by origin and destination (ICAO/IATA codes or a city like "Miami"), dates, model, size class or maximum price; sort by price or date. Use for "cheapest empty legs from Miami this week" or "empty legs to Aspen".

Plan requirement: free

- from (string, optional) Origin: codes (comma-separated) or a city name.

- to (string, optional) Destination: codes (comma-separated) or a city name.

- date_from (string, optional) Departing on/after (YYYY-MM-DD, default today).

- date_to (string, optional) Departing on/before (YYYY-MM-DD).

- model (string, optional) Jet model id or name.

- category (string, optional) Size class.

- max_price_usd (integer, optional) Only priced legs at or under this (USD).

- sort (string, optional) date (default) or price (cheapest first; unpriced legs dropped).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "from": "Miami",
  "sort": "price"
}
```

[Connection guide](https://www.pjlist.com/mcp)
