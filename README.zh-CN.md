[English](README.md) | [简体中文](README.zh-CN.md)

# English Coach 侧边栏插件

在独立的**侧边栏面板**中展示英文辅导反馈（评分、修正后的句子、正式 / 休闲 / 口语三种改写、简短笔记以及带 **🔊 美式发音** 的词汇卡片），不会刷屏聊天记录。

## 为什么更省 Token？
- 界面 HTML 存放在插件本地（`ui://english-coach/app.html`），**永远不会**写入聊天记录。
- 每次对话只需要向 `update_english_feedback` 工具发送精简的 JSON 反馈数据。

## 如何打开（Antigravity）
1. 前往 **Customizations / Plugins**，确保已启用 **English Coach**。
2. 点击侧边栏的 **`+`** 菜单并选择 **English Coach**（或直接让 Agent 帮你打开）。

## 配置全局规则（可选，但推荐）
想让 Agent 在你每次发英文消息时自动把反馈发送到侧边栏，可以把下面这段加到你的全局规则中：

```markdown
# English Coaching

For every message I write in English:
1. First, do my actual task normally and thoroughly in the conversation.
2. Do **not** print an English Feedback section or embed an inline vocabulary HTML widget in the conversation.
3. Instead, send the full feedback to the **English Coach** side pane by calling `update_english_feedback` on MCP server `english-coach_coach` with `scores`, `corrected`, `formal`, `casual`, `spoken`, `notes`, and `vocab`.
```

## 多平台支持（Antigravity / Codex / DSH）
- **Antigravity**：原生支持侧边栏面板（`plugin.json`、`mcp_config.json`、`aux_pane`）。
- **Codex / DSH**：仓库中已预留 `.codex-plugin/`、`.dsh-plugin/` 和标准 `.mcp.json`；共用同一个 `server/server.py`。在没有原生侧边栏的客户端中，也可以直接在浏览器打开 `http://127.0.0.1:8765` 查看实时更新的反馈页面。

## 环境要求
- 系统 `PATH` 中已安装 Python 3.9+（命令名为 `python`）。

## 许可证
本项目采用 **MIT + NO CLAUDE License (`MITNC-1.0`)**，详见 [LICENSE](LICENSE)。
