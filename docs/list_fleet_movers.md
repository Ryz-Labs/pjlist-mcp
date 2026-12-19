## list_fleet_movers

Fleet growth leaders

Which owners grew or shrank their US business jet fleets most over the last N months (net registrations added minus removed, new deliveries vs pre-owned). Filter by size category or model; sort=shed for the biggest sellers.

Plan requirement: free

- months (integer, optional) Window in months, 1-120 (default 12).

- category (string, optional) Size category.

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3).

- who (string, optional) Owner group (default: operators & companies).

- sort (string, optional) net (growers, default), shed (shrinkers), adds, removals.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "months": 12,
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
