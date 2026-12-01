"""server.json must match the code (MCP-SERVER-STANDARDS.md sections 6 and 7)."""

import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from zabbix_mcp_server.config import EnvVars
from zabbix_mcp_server.server import mcp

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
EXT = MANIFEST["_meta"]["io.modelcontextprotocol.registry/publisher-provided"][
    "cz.vitexsoftware.mcp"
]
# Identity of the server kind - must never change (section 6).
UUID = "11641d25-11fa-4c23-8af8-e841d8ce9b8f"


def _env_names():
    return {
        value
        for key, value in vars(EnvVars).items()
        if not key.startswith("_") and isinstance(value, str)
    }


def _manifest_env():
    return {v["name"]: v for v in MANIFEST["packages"][0]["environmentVariables"]}


def test_uuid_is_stable():
    assert EXT["uuid"] == UUID


def test_tools_match_registered():
    registered = {t.name for t in asyncio.run(mcp.list_tools())}
    assert {t["name"] for t in EXT["tools"]} == registered


def test_every_env_var_is_in_manifest():
    assert _env_names() == set(_manifest_env())


def test_every_env_var_is_in_readme():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in _env_names():
        assert f"`{name}`" in readme, name


def test_secrets_have_no_default():
    for var in _manifest_env().values():
        if var.get("isSecret"):
            assert "default" not in var, var["name"]


def test_versions_match_pyproject():
    import tomllib

    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    assert MANIFEST["version"] == version
    assert MANIFEST["packages"][0]["version"] == version


@pytest.mark.skipif(
    not Path("/usr/lib/mcprack/mcprack/manifest.py").exists(),
    reason="mcprack not installed",
)
def test_manifest_validates():
    env = dict(os.environ, PYTHONPATH="/usr/lib/mcprack")
    result = subprocess.run(
        ["/usr/bin/python3", "-m", "mcprack.manifest", "validate", str(ROOT / "server.json")],
        capture_output=True,
        text=True,
        env=env,
    )
    assert result.returncode == 0, result.stdout + result.stderr
