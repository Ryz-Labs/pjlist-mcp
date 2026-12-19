## find_cheapest_fuel

Cheapest posted jet fuel

Airports with publicly posted fuel prices, cheapest first: in a US state, or within a radius of an airport. Only airports that publish prices on their own website are covered (a few dozen in the US, some in Canada), so this is a lead, not the whole market. Use for "cheapest Jet A near Teterboro" or "in Texas".

Plan requirement: free

- state (string, optional) US state code, e.g. TX.

- near (string, optional) Airport code to search around, e.g. KTEB.

- radius_nm (integer, optional) With near: radius in nm, 10-1000 (default 250).

- fuel (string, optional) Fuel (default jet_a).

- country (string, optional) ISO country, e.g. US, CA.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "state": "CA",
  "limit": 10
}
```

[Connection guide](https://www.pjlist.com/mcp)
