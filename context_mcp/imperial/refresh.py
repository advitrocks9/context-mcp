"""Background refresh for the LaunchAgent: keep every Imperial session live.

Scientia renews cheaply through its 30-day refresh token. The rest are
re-harvested from the shared signed-in browser profile. A provider that has
fallen back to a login wall triggers one macOS notification.
"""

from __future__ import annotations

import sys

import httpx

from context_mcp import modules
from context_mcp.imperial import auth


def main() -> None:
    if modules.on("scientia"):
        try:
            auth.scientia_refresh()
        except httpx.HTTPError as exc:
            print(f"scientia refresh: {exc}", file=sys.stderr)
    print(auth.refresh())


if __name__ == "__main__":
    main()
