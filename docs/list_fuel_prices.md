## list_fuel_prices

Jet fuel prices

Public jet fuel price signals. kind=series (default): latest value of every public price series (EIA spot, official government prices), as published plus a USD/gal conversion. kind=airport: retail prices publicly owned airports post on their own websites. kind=eia: EIA spot history. Licensed benchmarks (Platts, Argus, OPIS, IATA) are not included.

Plan requirement: free

- kind (string, optional) Which dataset.

- airport (string, optional) kind=airport: ICAO code.

- country (string, optional) kind=series: ISO 3166-1 alpha-2 country.

- since (string, optional) kind=airport|eia: earliest date (YYYY-MM-DD).

- limit (integer, optional) Page size, 1-500 (default 50).

- cursor (string, optional) Opaque cursor from the previous page's next_cursor.

Example arguments

```json
{
  "kind": "series"
}
```

[Connection guide](https://www.pjlist.com/mcp)
