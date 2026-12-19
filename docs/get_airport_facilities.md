## get_airport_facilities

Airport facilities and based aircraft

FAA facility details for a US airport (tower and hours, runways with length/width/surface, fuel types, repair, hangars, oxygen, whether it charges a landing fee), the aircraft based there by type, annual operations, and how many business jets are registered within 25 nm by size class. Use for "how long is the runway at KASE", "how many jets are based at Teterboro".

Plan requirement: free

- icao (string, required) US airport code, e.g. KTEB.

Example arguments

```json
{
  "icao": "KTEB"
}
```

[Connection guide](https://www.pjlist.com/mcp)
