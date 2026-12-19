## list_jet_cards

Jet card and membership programs

Jet card, membership and fractional programs with their published hourly rates, minimum purchase, fees, guaranteed-availability terms and peak days, by provider (NetJets, Flexjet, Wheels Up, XO, VistaJet, Sentient …). Filter by provider, product type, size class or a jet model the provider flies. Use for "how much is a NetJets card", "cheapest super-midsize jet card" or "who offers Challenger 350 cards".

Plan requirement: free

- provider (string, optional) Provider slug or name, e.g. netjets, flexjet, wheels-up.

- product_type (string, optional) Program kind.

- category (string, optional) Size class of the jets the card buys.

- model (string, optional) Only providers whose fleet includes this jet model (id or name).

- sort (string, optional) rate (cheapest published hourly rate first) or provider (default).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "category": "Super-Midsize",
  "sort": "rate"
}
```

[Connection guide](https://www.pjlist.com/mcp)
