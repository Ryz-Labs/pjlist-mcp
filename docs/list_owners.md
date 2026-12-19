## list_owners

Largest business jet owners

US business jet owners (companies, fractional and charter operators, owner trusts, lessors, government) ranked by jets registered today, with 12-month adds and removals. Filter by name, kind or state, or by a model to rank owners of that model. Individuals are never listed.

Plan requirement: free

- q (string, optional) Part of the owner name (NetJets, Wheels Up, Wells Fargo).

- kind (string, optional) Owner kind.

- state (string, optional) Owner state, two letters.

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3). Ranks owners by how many of that model they hold.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "kind": "operator",
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
