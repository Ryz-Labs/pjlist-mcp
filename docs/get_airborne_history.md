## get_airborne_history

Airborne history for a jet model or maker

How many jets of a model (its ICAO type family), a maker, or given ICAO type codes were airborne over the last 24 hours, 7 days or 30 days, with the peak. Premium on the website. For the count airborne right now use get_live_airborne.

Plan requirement: pro

- model (string, optional) Catalog model id, e.g. gulfstream-g700.

- maker (string, optional) Manufacturer id, e.g. gulfstream (all its type families).

- type_codes (string, optional) Comma-separated ICAO type designators, e.g. GLF6,GA7C.

- range (string, optional) Window (default 24h).

Example arguments

```json
{
  "model": "gulfstream-g700",
  "range": "7d"
}
```

[Connection guide](https://www.pjlist.com/mcp)
