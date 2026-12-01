"""READ_ONLY mode blocks Zabbix API write methods before any network call.

Deviation from MCP-SERVER-STANDARDS.md section 2: the single passthrough
tool zabbix_api serves reads too, so it stays registered in read-only mode
and rejects write methods itself.
"""

import pytest

from zabbix_mcp_server import server
from zabbix_mcp_server.utils import is_read_only


def _call_zabbix_api(method):
    fn = server.zabbix_api
    fn = getattr(fn, "fn", fn)
    return fn(method)


def test_read_only_is_default(monkeypatch):
    monkeypatch.delenv("READ_ONLY", raising=False)
    assert is_read_only() is True


@pytest.mark.parametrize("method", ["host.create", "item.update", "trigger.delete"])
def test_write_method_rejected_in_read_only(monkeypatch, method):
    monkeypatch.setenv("READ_ONLY", "true")
    monkeypatch.setattr(
        server,
        "get_zabbix_client",
        lambda: pytest.fail("client must not be contacted in read-only mode"),
    )
    with pytest.raises(ValueError, match="(?i)read.only"):
        _call_zabbix_api(method)


def test_secret_not_in_error(monkeypatch):
    secret = "s3cr3t-token-value"
    monkeypatch.setenv("READ_ONLY", "true")
    monkeypatch.setenv("ZABBIX_TOKEN", secret)
    with pytest.raises(ValueError) as exc:
        _call_zabbix_api("host.delete")
    assert secret not in str(exc.value)
