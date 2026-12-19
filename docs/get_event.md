## get_event

Event details and private-jet fly-in tracker

One event by slug (from search or list_events): a big event that draws private-jet traffic (Super Bowl, Masters, F1 grands prix, Art Basel, Davos, Cannes …) with the airports used, FAA/official special procedures (reservations, PPR, TFRs) and published special-event fees; or a business-aviation trade show (NBAA-BACE, EBACE …). Includes the live fly-in tracker: business-jet arrivals and departures per day at the event airports from ADS-B, the busiest day, top jet types and origin airports, against a normal-days baseline.

Plan requirement: free

- slug (string, required) Event slug, e.g. super-bowl, art-basel-miami-beach, nbaa-bace-2026. A name also works ("Super Bowl").

- edition (string, optional) Start date (YYYY-MM-DD) of a past edition for the fly-in tracker; default the current/latest one.

Example arguments

```json
{
  "slug": "art-basel-miami-beach"
}
```

[Connection guide](https://www.pjlist.com/mcp)
