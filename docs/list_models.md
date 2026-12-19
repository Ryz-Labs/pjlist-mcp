## list_models

List business-jet models

Catalog of business-jet models with sourced specifications and the number currently on the US registry.

Plan requirement: free

- manufacturer (string, optional) Manufacturer id, e.g. gulfstream, bombardier, dassault.

- category (string, optional) Size category.

- in_production (string, optional) true or false.

- limit (integer, optional) Page size, 1-500 (default 50).

- cursor (string, optional) Opaque cursor from the previous page's next_cursor.

Example arguments

```json
{
  "manufacturer": "gulfstream",
  "limit": "5"
}
```

[Connection guide](https://www.pjlist.com/mcp)
