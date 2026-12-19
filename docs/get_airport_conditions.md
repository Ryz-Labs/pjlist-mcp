## get_airport_conditions

Weather, delays and TFRs at an airport

Current conditions at an airport: latest METAR and TAF with flight category (VFR/MVFR/IFR/LIFR), and for the business-jet airports PJ List tracks, live FAA ground stops, ground delay programs, departure/arrival delays, closures and VIP/event TFRs nearby. Use for "any delays at Teterboro right now", "weather at KASE". Informational only, not for flight planning.

Plan requirement: free

- icao (string, required) Airport ICAO code, e.g. KTEB.

Example arguments

```json
{
  "icao": "KTEB"
}
```

[Connection guide](https://www.pjlist.com/mcp)
