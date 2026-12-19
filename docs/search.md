## search

Search PJ List

Start here. One query across business-jet models (e.g. "G700", "Challenger 350"), airports (ICAO/IATA/FAA code, name or city), US tail numbers (N-numbers), aircraft owners and private-aviation companies (operators, brokers, FBO chains, manufacturers) and events (trade shows, plus big events like the Super Bowl, F1 or Davos that pull private-jet traffic). Each hit has its type, id, pjlist.com url and the tool to call next for details. Use short entity names, not whole questions.

Plan requirement: free

- q (string, required) Name, code or N-number, e.g. "G700", "KTEB", "Teterboro", "N1KE", "NetJets", "Super Bowl".

- types (string, optional) Comma-separated subset of: jet, airport, tail, owner, company, event (default all).

- limit (integer, optional) How many hits, 1-50 (default 10).

Example arguments

```json
{
  "q": "gulfstream g700"
}
```

[Connection guide](https://www.pjlist.com/mcp)
