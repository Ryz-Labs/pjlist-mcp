## estimate_landing_fees

Landing fee estimate for a jet

Estimated landing and related per-arrival charges for a business-jet model, priced on its MTOW from the airport operator's own published fee schedule. With airport: the line-by-line estimate there. Without airport: airports ranked by estimated cost for that jet (sort=priciest or cheapest). Use for "what does a G650 pay to land at Nice".

Plan requirement: free

- model (string, required) Catalog model id or name, e.g. bombardier-challenger-350, "G650".

- airport (string, optional) Airport code, e.g. KTEB. Leave out to rank airports.

- sort (string, optional) Without airport: order of the ranking (default priciest).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "model": "bombardier-challenger-350",
  "airport": "KTEB"
}
```

[Connection guide](https://www.pjlist.com/mcp)
