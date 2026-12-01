# Changelog

Debian packaging fork of [mpeirone/zabbix-mcp-server](https://github.com/mpeirone/zabbix-mcp-server)
(upstream base V2.0.0, last checked 2026-12-01). See `debian/changelog` for packaging details.

## 2.0.4 — 2026-12-01

- `server.json` manifest (MCP Registry format) listing all environment variables and tools;
  installed to `/usr/share/mcp-server-zabbix/server.json`, so mcprack shows the configuration.
- New launcher name `mcp-server-zabbix` (`zabbix-mcp` kept for compatibility).
- Tool titles, MCP tool annotations and parameter descriptions.
- `--version` / `--help`; `python3 -m zabbix_mcp_server`.
- `SKILL.md`, release Jenkins pipeline, DEP-8 manifest test.

## 2.0.3 — 2026-09-24

- Debian: recommend the `mcprack-mcp-server-zabbix` companion package.

## 2.0.2 — 2026-08-27

- Security: `READ_ONLY` defaults to `true` (fail-closed).

## 2.0.1 — 2026-08-27

- Debian: package renamed to `mcp-server-zabbix`, new `mcprack-mcp-server-zabbix` companion.
