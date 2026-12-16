# context-mcp

A local MCP server that gives Claude your Imperial coursework, mail and calendar, and
optionally LinkedIn and WhatsApp. macOS only.

## Setup

Paste this into Claude Code:

```
Set up context-mcp on my Mac. Clone https://github.com/advitrocks9/context-mcp to ~/.claude/mcp/context-mcp and follow the new-user setup in AGENTS.md. Ask me which modules I want before installing anything. Stop at every sign-in, I log in myself.
```

The agent asks which modules you want, installs what they need and waits while you
sign in to each one.

## Modules

| Module | What it reads | Sign-in |
| --- | --- | --- |
| `outlook` | Imperial Outlook mail and calendar | Imperial Microsoft account |
| `gmail` | Gmail and Google Calendar | Your own Google Cloud OAuth client |
| `scientia` | DoC modules, exercises, specs, resources, past papers, marks | DoC login |
| `labts` | DoC lab exercises, submissions, test results | DoC login |
| `canvas` | Canvas courses, pages, deadlines, announcements, files | Imperial Microsoft account |
| `panopto` | Lecture recordings and transcripts | Imperial Microsoft account |
| `ed` | Ed Discussion courses and threads | Imperial Microsoft account |
| `whatsapp` | WhatsApp Desktop chats and messages | WhatsApp Desktop |
| `linkedin` | Profiles, people and job search, feed, messages | LinkedIn |

Set `MODULES` in `.env` to a comma-separated list:

```
MODULES=outlook,canvas,panopto,ed
```

Empty turns everything on. After changing it, run `scripts/install-launchagents.sh`
and restart Claude Code.

## Tools

Each enabled module is one tool. Call it with `op="help"` to list its operations,
`op="schema"` for their arguments, then `op="<name>", params={...}` to run one.

- `mail` and `calendar` appear when `outlook` or `gmail` is on and cover whichever of
  the two are on.
- `imperial` appears when any Imperial module is on. It shows sign-in status,
  refreshes sessions and lists downloaded files.

`mail` can also draft, move, label, flag, mark read or spam, trash, and create
folders and filters. `calendar` can RSVP and create, update or delete events.

## Files

- Imperial downloads go to `~/Projects/imperial/files`, or `IMPERIAL_DIR` if set.
- Sign-ins and tokens live in `~/.config/context-mcp`.
- Two LaunchAgents refresh the Outlook and Imperial sign-ins every 8 hours and send a
  macOS notification when one needs a fresh sign-in.

## Check

```bash
uv run pytest
```

Tests run live against your accounts. The run ends with one line per module: passed
and failed counts, `disabled`, or `not set up` with the command that fixes it.

```bash
uv run ruff check .
```
