from __future__ import annotations

import os
from functools import cache

from context_mcp.common import load_env

ALL = ("outlook", "gmail", "scientia", "labts", "canvas", "panopto", "ed", "whatsapp", "linkedin")
MAIL = ("gmail", "outlook")
IMPERIAL = ("scientia", "labts", "canvas", "panopto", "ed")


@cache
def enabled() -> tuple[str, ...]:
    names = {n.strip().lower() for n in (os.environ.get("MODULES") or load_env().get("MODULES", "")).split(",") if n.strip()}
    unknown = names - set(ALL)
    if unknown:
        raise ValueError(f"Unknown MODULES: {', '.join(sorted(unknown))}. Valid: {', '.join(ALL)}")
    return tuple(n for n in ALL if not names or n in names)


def on(name: str) -> bool:
    return name in enabled()


def require(name: str) -> str:
    if not on(name):
        raise ValueError(f"{name} is not enabled. Add it to MODULES in .env and restart the server.")
    return name


def mail_providers() -> list[str]:
    return [p for p in MAIL if on(p)]


def imperial() -> list[str]:
    return [p for p in IMPERIAL if on(p)]


def tools() -> set[str]:
    out = set(imperial())
    if out:
        out.add("imperial")
    if mail_providers():
        out |= {"mail", "calendar"}
    return out | {n for n in ("whatsapp", "linkedin") if on(n)}


if __name__ == "__main__":
    print(" ".join(enabled()))
