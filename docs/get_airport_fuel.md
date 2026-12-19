## get_airport_fuel

Jet fuel price at an airport

Fuel prices posted by the airport itself (Jet A, Jet A with additive, SAF, 100LL; full/self service; USD per US gallon plus the posted local price) with the seller and source page, and the nearest public jet-fuel benchmark (EIA spot or an official government price) for context. Pair with get_airport for the FBOs on the field. Use for "what's Jet A at Teterboro".

Plan requirement: free

- icao (string, required) Airport code, e.g. KTEB.

Example arguments

```json
{
  "icao": "KMVY"
}
```

[Connection guide](https://www.pjlist.com/mcp)
