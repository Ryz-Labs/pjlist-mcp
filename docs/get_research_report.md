## get_research_report

One research report

One PJ List research report by slug (pj-index-weekly-YYYY-MM-DD or pj-index-monthly-YYYY-MM), or "latest": title, summary, headline stats with sources and the section outline. Premium members also get the written sections, tables and the fact sheet.

Plan requirement: free

- slug (string, required) Report slug from list_research_reports, or "latest".

- type (string, optional) With slug=latest: weekly or monthly (default either).

Example arguments

```json
{
  "slug": "latest"
}
```

[Connection guide](https://www.pjlist.com/mcp)
