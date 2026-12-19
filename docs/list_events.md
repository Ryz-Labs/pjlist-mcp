## list_events

Upcoming events

kind=industry (default): business-aviation trade shows and conferences (NBAA-BACE, EBACE …). kind=big: big events that pull private-jet traffic (Super Bowl, F1, Davos …) with the airports involved, official special procedures and published special-event fees.

Plan requirement: free

- kind (string, optional) Which events.

- from (string, optional) Only events ending on/after this date (YYYY-MM-DD, default today).

- country (string, optional) ISO 3166-1 alpha-2 country.

- airport (string, optional) kind=big: ICAO code of an affected airport.

- limit (integer, optional) Page size, 1-500 (default 50).

- cursor (string, optional) Opaque cursor from the previous page's next_cursor.

Example arguments

```json
{
  "limit": "5"
}
```

[Connection guide](https://www.pjlist.com/mcp)
