## get_airport_fuel_history

Posted fuel price history

Every posted fuel price an airport has published over time (or all airports when icao is left out), newest first, for trend questions like "has Jet A gone up at KMVY this year". Premium on the website.

Plan requirement: pro

- icao (string, optional) Airport code; leave out for all airports.

- days (integer, optional) Look-back days, 7-730 (default 365).

- fuel (string, optional) Only this fuel.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "icao": "KMVY",
  "days": 365
}
```

[Connection guide](https://www.pjlist.com/mcp)
