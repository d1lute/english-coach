[简体中文](README.md) | [English](README.en.md)

# English Coach 侧边栏插件

在独立的**侧边栏面板**中展示英文辅导反馈（评分、修正后的句子、正式 / 休闲 / 口语三种改写、简短笔记以及带 **🔊 美式发音** 的词汇卡片），不会刷屏聊天记录。

## 为什么更省 Token？
- 界面 HTML 存放在插件本地（`ui://english-coach/app.html`），**永远不会**写入聊天记录。
- 每次对话只需要向 `update_english_feedback` 工具发送精简的 JSON 反馈数据。

## 如何打开（Antigravity）
1. 前往 **Customizations / Plugins**，启用 **English Coach**。
2. 点击侧边栏的 **`+`** 菜单并选择 **English Coach**（或直接让 Agent 帮你打开）。

**开箱即用**：插件已内置 `rules/english-coaching.md` 规则，启用插件后会自动在每条英文消息时更新侧边栏，**无需**手动配置全局规则；禁用插件时规则也会自动停用。

## 多平台支持（Antigravity / Codex / DSH）
- **Antigravity**：原生支持侧边栏面板（`plugin.json`、`mcp_config.json`、`aux_pane`）。
- **Codex / DSH**：仓库中已预留 `.codex-plugin/`、`.dsh-plugin/` 和标准 `.mcp.json`；共用同一个 `server/server.py`。在没有原生侧边栏的客户端中，也可以直接在浏览器打开 `http://127.0.0.1:8765` 查看实时更新的反馈页面。

## 环境要求
- 系统 `PATH` 中已安装 Python 3.9+（命令名为 `python`）。

## 许可证
本项目采用 **MIT + NO CLAUDE License (`MITNC-1.0`)**，详见 [LICENSE](LICENSE)。
