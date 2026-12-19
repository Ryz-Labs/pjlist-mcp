## get_sec_financials

Public business-aviation company financials

Quarterly financials from SEC filings (10-Q/10-K) of public business-aviation companies: General Dynamics (Gulfstream: Aerospace segment), Textron (Textron Aviation segment), Embraer, Wheels Up and flyExclusive. Revenue, operating income, net income and backlog, by quarter, with the filing linked. Without `company`, the latest quarter for each.

Plan requirement: free

- company (string, optional) Ticker (GD, TXT, EMBJ, UP, FLYX), manufacturer (gulfstream, textron-aviation, embraer) or name.

- quarters (integer, optional) With company: how many recent quarters, 1-40 (default 8).

Example arguments

```json
{
  "company": "GD",
  "quarters": 4
}
```

[Connection guide](https://www.pjlist.com/mcp)
