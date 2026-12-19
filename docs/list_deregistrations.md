## list_deregistrations

Exports and deregistrations

US business jets leaving the FAA registry over the last N months: totals, exports by destination country and by model, monthly trend, and the latest cancellations (exported, expired, sold and not re-registered, …). Use for "how many jets were exported to Mexico this year" or "which models are leaving the US".

Plan requirement: free

- months (integer, optional) Look-back in months, 1-60 (default 12).

- country (string, optional) Export destination country name as the FAA records it (MEXICO, BRAZIL, SAN MARINO); lists exports to it only.

- exports_only (string, optional) true: list exports only.

- limit (integer, optional) How many rows, 1-100 (default 25).

Example arguments

```json
{
  "months": 12,
  "limit": 5
}
```

[Connection guide](https://www.pjlist.com/mcp)
