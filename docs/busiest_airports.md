## busiest_airports

Busiest business-jet airports

Ranking of the busiest private/business-jet airports. period=now: departures + arrivals over the last few hours (live). period=week: an ADS-B week worldwide, US or Europe. period=month|quarter|year: FAA ATADS business-aviation operations at US towered airports. Use for "busiest private jet airports this week" or "right now".

Plan requirement: free

- period (string, optional) Which ranking (default week).

- date (string, optional) week/month/quarter/year: any day inside the period (YYYY-MM-DD); default the latest complete one.

- scope (string, optional) period=week: region.

- state (string, optional) US state code (week/month/quarter/year).

- hours (integer, optional) period=now: look-back hours, 1-24 (default 3).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "period": "week",
  "limit": 10
}
```

[Connection guide](https://www.pjlist.com/mcp)
