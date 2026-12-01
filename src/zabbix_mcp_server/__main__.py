"""Allow ``python3 -m zabbix_mcp_server``."""

import sys

from zabbix_mcp_server.server import main

if __name__ == "__main__":
    sys.exit(main())
