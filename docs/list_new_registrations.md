## list_new_registrations

New US registrations

Business jets newly registered in the US over the last N days: kind=new_delivery for factory-new jets (who is taking delivery of what), kind=recertified for pre-owned jets issued a new registration (usually a sale). Company buyers named; private individuals not.

Plan requirement: free

- kind (string, optional) new_delivery (default) or recertified.

- days (integer, optional) Look-back in days, 1-365 (default 30).

- model (string, optional) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "kind": "new_delivery",
  "days": 30,
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
