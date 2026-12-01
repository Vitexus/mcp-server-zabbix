---
name: mcp-server-zabbix
description: Query (and, when explicitly enabled, change) a Zabbix monitoring server through the Zabbix API - hosts, items, triggers, problems, events, history, templates, maintenance.
---

# Zabbix MCP server

Use this server when the user asks about the state of monitored infrastructure in Zabbix:
current problems, host availability, item values and history, triggers, maintenance windows,
templates or configuration.

## Tools

| Tool | Class | Use |
|---|---|---|
| `zabbix_api_list` | read-only (local) | Discover API objects and their methods (`host` → `get`, `create`, …). |
| `zabbix_api_docs` | read-only | Parameters of one API method (`host.get`), for the server's Zabbix version. |
| `zabbix_api` | passthrough (may be destructive) | Call any API method, e.g. `problem.get`, `host.get`, `history.get`. |

## Workflow

1. Not sure which method? `zabbix_api_list(object="problem")`.
2. Not sure about parameters? `zabbix_api_docs("problem.get")`.
3. Call `zabbix_api("problem.get", {"recent": true, "sortfield": ["eventid"], "sortorder": "DESC", "limit": 20})`.
4. Keep results small: use `output` field lists, `limit`, `filter`/`search`, `selectHosts` only when needed.

## Safety

- The server is **read-only by default** (`READ_ONLY=true`): only `*.get`, `*.version`, `*.check`, `*.export`
  methods pass. Write methods (`create`, `update`, `delete`, `acknowledge`, …) are rejected.
- Even with `READ_ONLY=false`, ask the user for confirmation before any create/update/delete call.
- `ZABBIX_API_WHITELIST` / `ZABBIX_API_BLACKLIST` may further restrict the allowed methods.
