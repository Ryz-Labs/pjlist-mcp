## get_owner

Owner fleet profile

One owner's US business jet fleet: jets registered today grouped by model (with tail numbers), 12-month adds/removals and recent purchases, sales, deliveries and exports. Use for "how many G650s does Wheels Up have" or "what has Flexjet bought this year". Accepts the owner's name or profile slug; companies, operators and trusts only.

Plan requirement: free

- owner (string, required) Owner name or slug (wheels-up, Flexjet, "Wells Fargo Trust").

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3). Optional: only that model in the fleet list.

- limit (integer, optional) Recent transactions to list, 1-100 (default 15).

Example arguments

```json
{
  "owner": "Wheels Up",
  "model": "Challenger 350"
}
```

[Connection guide](https://www.pjlist.com/mcp)
