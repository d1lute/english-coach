#!/usr/bin/env python3
"""Minimal zero-dependency stdio MCP server for the English Coach side-pane app."""

import argparse
import http.server
import json
import sys
import threading
from pathlib import Path

APP_URI = "ui://english-coach/app.html"
APP_HTML_PATH = Path(__file__).parent / "app.html"
LIVE_PORT = 8765

TOOLS = [
    {
        "name": "open_english_coach",
        "title": "English Coach",
        "description": "Open the English Coach side-pane panel showing the latest feedback.",
        "inputSchema": {"type": "object", "properties": {}},
        "_meta": {
            "ui": {"resourceUri": APP_URI},
            "com.google.antigravity/ui": {
                "entrypoints": [
                    {"type": "aux_pane", "title": "English Coach"}
                ]
            },
        },
    },
    {
        "name": "update_english_feedback",
        "title": "Update English Feedback",
        "description": "Update the English Coach side-pane with new feedback JSON without printing it in chat.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "scores": {
                    "type": "object",
                    "properties": {
                        "grammar": {"type": "number"},
                        "naturalness": {"type": "number"},
                        "clarity": {"type": "number"},
                        "reason": {"type": "string"},
                        "grammarReason": {"type": "string"},
                        "naturalnessReason": {"type": "string"},
                        "clarityReason": {"type": "string"},
                    },
                },
                "corrected": {"type": "string"},
                "formal": {"type": "string"},
                "casual": {"type": "string"},
                "spoken": {"type": "string"},
                "notes": {"type": "array", "items": {"type": "string"}},
                "vocab": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "word": {"type": "string"},
                            "ipa": {"type": "string"},
                            "stress": {"type": "string"},
                            "zh": {"type": "string"},
                        },
                        "required": ["word", "zh"],
                    },
                },
            },
        },
        "_meta": {
            "ui": {"resourceUri": APP_URI},
        },
    },
]


def load_latest(data_file: Path) -> dict:
    if data_file.exists():
        try:
            return json.loads(data_file.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "scores": {"grammar": 0, "naturalness": 0, "clarity": 0, "reason": "No feedback yet."},
        "corrected": "Send a message in English to see feedback here.",
        "formal": "",
        "casual": "",
        "spoken": "",
        "notes": [],
        "vocab": [],
    }


def save_latest(data_file: Path, payload: dict) -> None:
    data_file.parent.mkdir(parents=True, exist_ok=True)
    data_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def send(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def start_live_server(data_file: Path, port: int = LIVE_PORT) -> None:
    def render_html() -> bytes:
        html = APP_HTML_PATH.read_text(encoding="utf-8")
        initial = json.dumps(load_latest(data_file), ensure_ascii=False)
        return html.replace("/*__INITIAL_FEEDBACK__*/null", initial).encode("utf-8")

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path.startswith("/api/latest"):
                body = json.dumps(load_latest(data_file), ensure_ascii=False).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                body = render_html()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        def log_message(self, format: str, *args) -> None:
            return

    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    except OSError:
        return
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()


def main() -> None:
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--data_dir", default=str(Path(__file__).parent / "data"))
    args = parser.parse_args()
    data_file = Path(args.data_dir) / "latest_feedback.json"
    start_live_server(data_file)

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if method == "initialize":
            send({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": params.get("protocolVersion", "2024-11-05"),
                    "capabilities": {
                        "tools": {},
                        "resources": {},
                    },
                    "serverInfo": {"name": "english-coach", "version": "1.0.0"},
                },
            })
        elif method == "notifications/initialized":
            continue
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": req_id, "result": {}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "resources/list":
            send({
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "resources": [
                        {
                            "uri": APP_URI,
                            "name": "English Coach",
                            "mimeType": "text/html;profile=mcp-app",
                        }
                    ]
                },
            })
        elif method == "resources/read":
            uri = params.get("uri")
            if uri == APP_URI:
                html = APP_HTML_PATH.read_text(encoding="utf-8")
                initial = json.dumps(load_latest(data_file), ensure_ascii=False)
                html = html.replace("/*__INITIAL_FEEDBACK__*/null", initial)
                send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "contents": [
                            {
                                "uri": APP_URI,
                                "mimeType": "text/html;profile=mcp-app",
                                "text": html,
                                "_meta": {
                                    "ui": {
                                        "prefersBorder": False,
                                        "csp": {
                                            "connectDomains": [f"http://127.0.0.1:{LIVE_PORT}"]
                                        },
                                    }
                                },
                            }
                        ]
                    },
                })
            else:
                send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32002, "message": f"Unknown resource: {uri}"},
                })
        elif method == "tools/call":
            name = params.get("name")
            tool_args = params.get("arguments") or {}
            if name == "open_english_coach":
                payload = load_latest(data_file)
                send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": "Opened English Coach side pane."}],
                        "structuredContent": payload,
                    },
                })
            elif name == "update_english_feedback":
                save_latest(data_file, tool_args)
                send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": "Updated English Coach panel."}],
                        "structuredContent": tool_args,
                    },
                })
            else:
                send({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                })
        elif req_id is not None:
            send({
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
