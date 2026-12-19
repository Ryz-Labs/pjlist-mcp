## get_index

Get one index with its history

One PJ List market index with its value history (most recent first). 404 not_available until the indices dataset is published.

Plan requirement: free

- slug (string, required) Index slug.

- since (string, optional) Earliest value date (YYYY-MM-DD).

- limit (integer, optional) Page size, 1-500 (default 50).

- cursor (string, optional) Opaque cursor from the previous page's next_cursor.

Example arguments

```json
{
  "slug": "bizav-activity"
}
```

[Connection guide](https://www.pjlist.com/mcp)
