"""Every tool must carry a title and complete ToolAnnotations."""

import asyncio

from zabbix_mcp_server.server import mcp


def test_every_tool_has_title_and_annotations():
    tools = asyncio.run(mcp.list_tools())
    assert tools
    for tool in tools:
        assert tool.title and tool.title != tool.name, tool.name
        a = tool.annotations
        assert a is not None, tool.name
        for hint in (
            "read_only_hint",
            "destructive_hint",
            "idempotent_hint",
            "open_world_hint",
        ):
            assert getattr(a, hint) is not None, f"{tool.name}: {hint} unset"
        assert not (a.read_only_hint and a.destructive_hint), tool.name


def test_tool_names_match_annotations():
    """get_/list_/search_ names are read-only; delete/remove names are destructive."""
    tools = asyncio.run(mcp.list_tools())
    for tool in tools:
        a = tool.annotations
        bare = tool.name.removeprefix("zabbix_api_")
        if bare.startswith(("get", "list", "search")) or tool.name.startswith(
            ("get_", "list_", "search_")
        ):
            assert a.read_only_hint is True, tool.name
        if "delete" in tool.name or "remove" in tool.name:
            assert a.destructive_hint is True, tool.name


def test_every_parameter_has_description():
    tools = asyncio.run(mcp.list_tools())
    for tool in tools:
        props = (tool.parameters or {}).get("properties", {})
        for pname, schema in props.items():
            assert schema.get("description"), f"{tool.name}.{pname} lacks description"
