## get_fbo_market

US FBO market: chains, ownership and deals

The US FBO (fixed-base operator) market: chains ranked by locations and share (Signature, Atlantic, Million Air …) with their owners (private-equity and infrastructure funds), and FBO acquisitions and deals with sources. Pass chain for one chain's locations and deals, or airport for who runs the FBOs there, the airport's competition figures and deals touching it.

Plan requirement: free

- chain (string, optional) Chain slug, e.g. signature, atlantic, million-air, sheltair.

- airport (string, optional) ICAO code, e.g. KTEB.

- limit (integer, optional) How many chains/deals/locations, 1-100 (default 15).

Example arguments

```json
{
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
