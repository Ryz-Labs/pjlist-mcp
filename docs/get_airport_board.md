## get_airport_board

Live departures and arrivals board

Business-jet departures and arrivals, newest first, with jet model, time and the other airport: for one airport (or nationwide / one US state / one model without icao). Updates every minute. Free plans see the latest 10 departures and 10 arrivals of the last 24 h; Premium sees every movement and, with days_back, any of the last 30 days. Use for "what's departing KVNY right now".

Plan requirement: free

- icao (string, optional) Airport code, e.g. KVNY. Leave out for the live board across all airports.

- state (string, optional) Without icao: US state code.

- model (string, optional) Without icao: catalog model id, e.g. gulfstream-g700.

- kind (string, optional) Only departures or arrivals.

- days_back (integer, optional) With icao: a past local day, 1-30 days ago (Premium).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "icao": "KVNY"
}
```

[Connection guide](https://www.pjlist.com/mcp)
