## list_intl_tails

Non-US business jet registers

Business jets on the Canadian, Brazilian and Australian civil registers: filter by country, model or company owner. Owners are companies only (private individuals are removed). For a single mark use get_tail.

Plan requirement: free

- country (string, optional) Register.

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3).

- owner (string, optional) Part of a company owner name.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "country": "CA",
  "model": "Challenger 350",
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
