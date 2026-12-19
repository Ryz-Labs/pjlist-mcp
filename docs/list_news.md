## list_news

Latest business-aviation news

Latest private / business-aviation headlines (NBAA, GAMA, FAA, EASA, manufacturers, FLYING, Robb Report, CNBC and more, refreshed hourly), newest first, each with publisher, date, excerpt and the link to the original article. Filter by manufacturer (e.g. "latest news about Gulfstream"), by jet model id, or by free text.

Plan requirement: free

- manufacturer (string, optional) Manufacturer: gulfstream, bombardier, textron, cessna, dassault, embraer, pilatus, honda, cirrus, airbus, boeing, or any manufacturer id.

- model (string, optional) Jet model id, e.g. gulfstream-g700 (from search).

- q (string, optional) Words in the title, excerpt or publisher, e.g. "NetJets", "SAF", "FAA".

- since (string, optional) Only items published on/after this date (YYYY-MM-DD).

- limit (integer, optional) How many items, 1-50 (default 15).

Example arguments

```json
{
  "manufacturer": "gulfstream",
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
