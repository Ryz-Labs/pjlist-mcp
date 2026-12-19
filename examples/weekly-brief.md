# Build a sourced weekly private jet briefing

In a connected client ask for the following.

> Use PJ List to find the two latest complete published weekly reports. Give the date windows, how many days were actually observed, the daily airport movements and the change between daily averages. Link both reports. Separate spot fuel trends from local prices, state what is missing and avoid extrapolating across missing dates.

1. Call [list_research_reports](../docs/list_research_reports.md) and pick two consecutive weeks. Retrieve each using [get_research_report](../docs/get_research_report.md) with its own slug.
2. Check [get_data_freshness](../docs/get_data_freshness.md). Preserve published windows even if newer data exists.
3. Compare like units. An arrival and departure can each count as a movement. Do not describe movements as unique flights.

## Worked example

| Reporting week | Observed days | Movements per observed day |
| --- | ---: | ---: |
| [Nov 30 – Dec 6, 2026](https://www.pjlist.com/research/pj-index-weekly-2026-11-30) | 7 | 15,883 |
| [Dec 7 – 13, 2026](https://www.pjlist.com/research/pj-index-weekly-2026-12-07) | 6 | 16,743 |

The daily average rose by 860 movements, about 5.4%. Comparing totals would suggest a decline because the second week has one fewer day of coverage. We do not know what happened on the missing day.

The second report puts Gulf Coast jet fuel spot at $2.958 per gallon. For local retail prices, request [get_airport_fuel](../docs/get_airport_fuel.md) with a specific ICAO and include the observation date. The spot series cannot fill an empty local quote.
