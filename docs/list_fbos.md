## list_fbos

List FBOs

FBO directory: name, chain, contact, fuel brand and services, each with the page it was read from.

Plan requirement: free

- airport (string, optional) ICAO code to filter by.

- chain (string, optional) Chain name, e.g. Signature, Atlantic, Jet Aviation.

- q (string, optional) Search FBO name.

- limit (integer, optional) Page size, 1-500 (default 50).

- cursor (string, optional) Opaque cursor from the previous page's next_cursor.

Example arguments

```json
{
  "airport": "KVNY"
}
```

[Connection guide](https://www.pjlist.com/mcp)
