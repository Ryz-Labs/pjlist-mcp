## search_tails

Search the US business jet registry

Find US-registered business jets by model, owner (company) name, owner state, year built or fractional status, with a total count. Use for "list the G650s registered in Texas", "which jets does a company own", "how many 2024 Challenger 3500s are registered". Each row links to its tail page.

Plan requirement: free

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3).

- q (string, optional) Tail or serial prefix, or part of a company owner name.

- state (string, optional) Owner state, two letters (TX).

- year_min (integer, optional) Built in or after this year.

- year_max (integer, optional) Built in or before this year.

- owner_type (string, optional) FAA registrant type.

- fractional (string, optional) true: fractional-program aircraft only.

- sort (string, optional) Order (default year-desc).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "model": "G650",
  "state": "TX",
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
