# context-mcp Agent Notes

## Project

A local FastMCP server over stdio for mail, calendar, LinkedIn, WhatsApp and Imperial
coursework. `MODULES` in `.env` sets which modules are on, and
`context_mcp/modules.py` reads it.

## New-user setup

1. Clone the repo to `~/.claude/mcp/context-mcp` if it is not there, and work from
   that directory.

2. Show the user the module table in `README.md` and ask which modules they want.
   Copy `.env.example` to `.env` if there is no `.env`, then set `MODULES` to their
   list.

3. Run `scripts/setup.sh`. It installs dependencies, installs the LaunchAgents for
   the enabled modules and registers the server with Claude Code. It needs
   Homebrew.

4. Sign in to each enabled module:

   - `outlook`: `uv run python -m context_mcp.mail.setup`. This also signs in
     Canvas, Panopto and Ed.
   - Imperial modules: `uv run python -m context_mcp.imperial.setup`, then
     `uv run python -m context_mcp.imperial.refresh`. Every enabled module should
     print `ok`.
   - `gmail`: the user creates a Desktop OAuth client in Google Cloud with the Gmail
     and Google Calendar APIs enabled, and publishes the consent screen. Put the
     client id and secret in `.env` as `GMAIL_CLIENT_ID` and `GMAIL_CLIENT_SECRET`,
     then run `uv run python -m context_mcp.mail.auth`.
   - `linkedin`: `uv run python -m context_mcp.linkedin.login`.
   - `whatsapp`: sign in to WhatsApp Desktop and give the app that runs Claude Code
     Full Disk Access.

5. Have the user restart Claude Code so it loads the server.

6. Run `uv run pytest` and show the user the connectors summary. Enabled modules
   should pass and the rest should say `disabled`. A module that says `not set up`
   names the command that fixes it.
