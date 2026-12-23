[简体中文](README.md) | [English](README.en.md)

# English Coach Side-Pane Plugin

Displays English coaching feedback (scores, corrected sentence, formal/casual/spoken rewrites, quick notes, and **🔊 US** vocabulary cards) in a dedicated **side pane** instead of inside your main conversation history.

## Why this saves tokens
- The UI HTML lives in the plugin (`ui://english-coach/app.html`) and is **never** stored in your chat transcript.
- Only compact feedback JSON is sent to the `update_english_feedback` tool (and you can even turn off the always-on chat rule once you're happy with the side pane).

## How to open (Antigravity)
1. Go to **Customizations / Plugins** and enable **English Coach**.
2. Open the side pane **`+`** menu and pick **English Coach** (or ask the agent to open it).

**Zero-config**: The plugin bundles `rules/english-coaching.md`, so feedback updates automatically on every English message as soon as the plugin is enabled — no manual global rule needed. Disabling the plugin turns the rule off cleanly too.

## Multi-harness layout (Antigravity / Codex / DSH)
- **Antigravity**: Native side-pane support (`plugin.json`, `mcp_config.json`, `aux_pane`).
- **Codex / DSH**: Placeholder directories (`.codex-plugin/`, `.dsh-plugin/`) and a standard `.mcp.json` are included, sharing the same `server/server.py`. On clients without a native side pane, you can open `http://127.0.0.1:8765` in a browser tab for the same live-updating UI.

## Requirements
- Python 3.9+ available on your `PATH` as `python`.

## License
**MIT + NO CLAUDE License (`MITNC-1.0`)** — see [LICENSE](LICENSE).
