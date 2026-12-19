## get_airport_activity

Business-jet activity at an airport

How busy an airport is with business jets: daily departures and arrivals over the last N days, this week vs last, the most-flown jet models, the top connected airports (outbound and inbound flights; pairs with 3+ flights) and the busiest weekday (ADS-B), plus FAA trailing-12-month business-aviation operations and national rank for US towered airports. Use for "how busy is Aspen with private jets", "which jets fly into KTEB most", "where do private jets from Teterboro go".

Plan requirement: free

- icao (string, required) Airport code, e.g. KTEB.

- days (integer, optional) Window in days, 7-90 (default 30).

Example arguments

```json
{
  "icao": "KTEB",
  "days": 30
}
```

[Connection guide](https://www.pjlist.com/mcp)
