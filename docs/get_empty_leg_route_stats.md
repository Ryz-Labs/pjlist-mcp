## get_empty_leg_route_stats

Empty-leg history for a route or city

What empty legs out of an airport or city (optionally to a destination) looked like over the last 7-90 days: how many were posted, price spread (min, quartiles, median, max), the jets used, top destinations and busiest weekdays. Use for "how often are there empty legs from Teterboro to Palm Beach and what do they cost".

Plan requirement: free

- from (string, required) Origin codes or city name.

- to (string, optional) Destination codes or city name.

- days (integer, optional) Look-back window, 7-90 days (default 30).

Example arguments

```json
{
  "from": "KOPF,KFLL,KMIA",
  "days": 90
}
```

[Connection guide](https://www.pjlist.com/mcp)
