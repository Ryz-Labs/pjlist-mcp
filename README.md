# PJ List · private jet data for AI agents

Connect a remote, read-only MCP server to research business jets, registrations, airport activity, FBOs, posted fuel prices and aircraft markets. No local server required.

**Streamable HTTP** · https://www.pjlist.com/api/mcp

In a compatible Claude or ChatGPT workspace add the URL as a custom remote connector or app, sign in with PJ List, then try one of the questions below. Availability depends on your plan and administrator settings. For Claude Code run

```sh
claude mcp add --transport http pjlist https://www.pjlist.com/api/mcp
```

Open /mcp in Claude Code to authenticate. For Cursor merge [this configuration](examples/cursor/mcp.json) into .cursor/mcp.json. For VS Code merge [this file](examples/vscode/mcp.json) into .vscode/mcp.json. Never commit keys.

| Ask | Expected tools |
|---|---|
| Which aircraft fit eight passengers from KTEB to EGLF? Compare two candidates and state assumptions. | [Mission](docs/find_jets_for_mission.md), [compare](docs/compare_jets.md) |
| What fuel prices are posted at KMVY? Separate local quotes from benchmarks and report dates. | [Fuel](docs/get_airport_fuel.md), [freshness](docs/get_data_freshness.md) |
| Which FBOs serve Van Nuys and how busy was it last month? | [FBOs](docs/list_fbos.md), [activity](docs/get_airport_activity.md) |

Use for research only. Verify operational decisions independently. A registered entity may differ from the beneficial owner. Missing prices do not mean zero.

[Plans and setup](https://www.pjlist.com/mcp) · [All tool examples](docs/) · [Machine-readable catalog](tools.json) · [Full reference](llms-full.txt) · [Market research](https://www.pjlist.com/research)

## REST clients

Enterprise key required for REST. The [OpenAPI schema](openapi.json) describes REST coverage, which differs from MCP. Run python3 pjlist.py with PJLIST_API_KEY set, or use TypeScript on the server.

```ts
import {get} from './pjlist.ts'
console.log(await get(process.env.PJLIST_API_KEY!, ['airports','KTEB']))
```

## Evaluate routing

[cases.json](cases.json) contains 55 explicit catalog tests and 45 conversational requests. Give the assistant only the prompt. Record its first call in a JSON array of objects with id, tool and arguments. Run python3 evaluate.py answers.json for exact tool and argument matches. Review equivalent arguments manually. These fixtures measure routing, not model rankings or aviation accuracy. Run python3 generate.py to reproduce the docs from the pinned public catalog.

## Discovery and validation

[Official MCP Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers?search=pjlist) · [Interactive tool preview](https://www.pjlist.com/mcp/examples) · [Agent Plugins package](plugin/)

The portable plugin includes a read-only remote server configuration and research skill. Sign in using OAuth in a compatible client. Test client request construction offline with `python3 -B -m unittest test_clients` and `node --experimental-strip-types test_clients.mjs` on Node 22.20+. CI also compares the tool catalog with production daily.

[Worked example · build a sourced weekly aviation briefing](examples/weekly-brief.md)

## Calling MCP from a service

Use the Enterprise bearer key only in a trusted server environment. Each example initializes a stateless PJ List session and makes one tool call. For OAuth sign-in use the hosted client setup above.

```python
from pjlist import call_tool
print(call_tool("get_airport_fuel", {"icao": "KMVY"}))
```

```ts
import {callTool} from './pjlist.ts'
console.log(await callTool(process.env.PJLIST_API_KEY!, 'get_airport_fuel', {icao:'KMVY'}))
```
