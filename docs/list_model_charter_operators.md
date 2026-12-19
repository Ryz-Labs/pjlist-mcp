## list_model_charter_operators

Charter operators flying a model

Part 135 charter operators that have a given jet model on their FAA operating certificate, with how many of that model each lists and its total jet count. Use for "which charter operators fly Challenger 350s" or "who offers G650 charter".

Plan requirement: free

- model (string, required) Jet model: catalog id (gulfstream-g650) or name (G650, Challenger 350, Citation CJ3).

- state (string, optional) Operator state, two letters.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "model": "Challenger 350",
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
