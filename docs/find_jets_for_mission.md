## find_jets_for_mission

Mission Finder: which jets fly this trip

Jets that fly every leg nonstop with the passengers aboard, using the site's Mission Finder rule (planning range with a 15% margin, seat count, runway and high-field screening flags). Give a home airport and up to 4 destinations, or just a distance. Optional mode (charter, preowned, new), max new list price and size class. Use for "what jet can fly Teterboro to London with 8 people" or "cheapest new jet that does 3,000 nm".

Plan requirement: free

- from (string, optional) Home airport ICAO/IATA code (e.g. KTEB).

- to (string, optional) Destination codes, comma-separated, up to 4 (e.g. EGLF,KASE).

- distance_nm (integer, optional) Instead of airports: the longest nonstop leg in nautical miles.

- pax (integer, optional) Passengers, 1-19 (default 4).

- mode (string, optional) charter (default: on the US registry or in production), preowned (on the US registry) or new (in production).

- max_price_usd (integer, optional) Only jets whose published new list price is at most this (mode=new).

- category (string, optional) Size class.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "from": "KTEB",
  "to": "EGLF",
  "pax": 8
}
```

[Connection guide](https://www.pjlist.com/mcp)
