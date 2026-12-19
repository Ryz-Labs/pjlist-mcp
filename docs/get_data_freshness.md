## get_data_freshness

Data freshness

What PJ List data is updated when: every dataset (FAA registry, ADS-B flights, fuel prices, news, events, SEC filings …) with its source, licence, update cadence, last update, the date the data is as of and whether it is on time. Use it to say how current an answer is.

Plan requirement: free

- q (string, optional) Filter datasets by name or category, e.g. "registry", "fuel", "flights".

Example arguments

```json
{
  "q": "registry"
}
```

[Connection guide](https://www.pjlist.com/mcp)
