## list_oem_deliveries

New jet deliveries by maker and model

Business-jet deliveries per year from GAMA shipment reports and the makers' own filings: totals by manufacturer (with billings) or the model lines of one maker or one model. Free covers the current year and the two before; Pro every year since 2015. Use for "how many G700s were delivered", "Bombardier deliveries 2025" or "which OEM delivered the most jets".

Plan requirement: free

- oem (string, optional) Maker id: gulfstream, bombardier, textron-aviation, embraer, dassault, honda, pilatus, cirrus, eclipse, airbus, boeing.

- model (string, optional) Model id or name: delivery lines that include it.

- year (integer, optional) Calendar year (default: every year you can see).

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "oem": "gulfstream"
}
```

[Connection guide](https://www.pjlist.com/mcp)
