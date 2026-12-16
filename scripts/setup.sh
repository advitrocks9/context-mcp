#!/bin/sh
set -eu

cd "$(dirname "$0")/.."

command -v brew >/dev/null || { echo "Homebrew is required. Install it from https://brew.sh and rerun." >&2; exit 1; }
command -v uv >/dev/null || brew install uv
command -v node >/dev/null || brew install node
command -v agent-browser >/dev/null || npm install -g agent-browser
agent-browser install
uv sync --frozen

modules=$(uv run --frozen python -m context_mcp.modules)
echo "modules: $modules"

case " $modules " in *" linkedin "*) uv run --frozen patchright install chromium ;; esac

scripts/install-launchagents.sh

if command -v claude >/dev/null; then
    claude mcp remove -s user context >/dev/null 2>&1 || true
    claude mcp add -s user context -- uv run --directory "$PWD" python server.py
else
    echo "claude CLI not found. Register the server with:"
    echo "  claude mcp add -s user context -- uv run --directory \"$PWD\" python server.py"
fi
