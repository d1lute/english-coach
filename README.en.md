[简体中文](README.md) | [English](README.en.md)

# English Coach Side-Pane Plugin

Displays English coaching feedback (scores, corrected sentence, formal/casual/spoken rewrites, quick notes, and **🔊 US** vocabulary cards) in a dedicated **side pane** instead of inside your main conversation history.

## Why this saves tokens
- The UI HTML lives in the plugin (`ui://english-coach/app.html`) and is **never** stored in your chat transcript.
- Only compact feedback JSON is sent to the `update_english_feedback` tool (and you can even turn off the always-on chat rule once you're happy with the side pane).

## How to open
1. Go to **Customizations / Plugins** and make sure **English Coach** is enabled.
2. Open the side pane **`+`** menu and pick **English Coach** (or ask the agent to open it).

## Setup rule (optional but recommended)
To automatically send English feedback to the side pane on every English message, add this to your global rules:

```markdown
# English Coaching

For every message I write in English:
1. First, do my actual task normally and thoroughly in the conversation.
2. Do **not** print an English Feedback section or embed an inline vocabulary HTML widget in the conversation.
3. Instead, send the full feedback to the **English Coach** side pane by calling `update_english_feedback` on MCP server `english-coach_coach` with `scores`, `corrected`, `formal`, `casual`, `spoken`, `notes`, and `vocab`.
```

## Multi-harness layout (Antigravity / Codex / DSH)
- **Antigravity**: Native side-pane support (`plugin.json`, `mcp_config.json`, `aux_pane`).
- **Codex / DSH**: Placeholder directories (`.codex-plugin/`, `.dsh-plugin/`) and a standard `.mcp.json` are included, sharing the same `server/server.py`. On clients without a native side pane, you can open `http://127.0.0.1:8765` in a browser tab for the same live-updating UI.

## Requirements
- Python 3.9+ available on your `PATH` as `python`.

## License
**MIT + NO CLAUDE License (`MITNC-1.0`)** — see [LICENSE](LICENSE).
