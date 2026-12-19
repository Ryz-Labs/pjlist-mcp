## get_model_safety

Safety record of a jet model

NTSB accidents and incidents for one model (counts, accident rate per 1,000 US-registered aircraft over 10 years, latest events with probable cause), FAA airworthiness directives and the most-reported Service Difficulty Report systems (ATA chapters). Use for "is the Citation X safe", "Learjet 35 accidents" or "ADs on the Challenger 350".

Plan requirement: free

- model (string, required) Model id or name.

- limit (integer, optional) Latest events and ADs to list, 1-50 (default 10).

Example arguments

```json
{
  "model": "Learjet 35"
}
```

[Connection guide](https://www.pjlist.com/mcp)
