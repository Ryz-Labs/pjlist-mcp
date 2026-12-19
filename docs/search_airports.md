## search_airports

Search airports

Find airports worldwide by code (ICAO, IATA or FAA, e.g. KTEB, TEB, NCE), name or city ("Teterboro", "Van Nuys", "Aspen", "Nice"), optionally within a country or US state. Use it to get the ICAO code the other airport tools take.

Plan requirement: free

- q (string, required) Code, name or city.

- country (string, optional) ISO 3166-1 alpha-2 country, e.g. US, FR.

- state (string, optional) US state code, e.g. CO.

- limit (integer, optional) How many rows, 1-50 (default 10).

Example arguments

```json
{
  "q": "van nuys"
}
```

[Connection guide](https://www.pjlist.com/mcp)
