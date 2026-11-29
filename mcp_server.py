"""轻量 MCP stdio 服务：JSON-RPC 2.0，无外部依赖。

启动：python3 mcp_server.py
协议：initialize / tools/list / tools/call
"""
from __future__ import annotations
import sys, json, os
from pathlib import Path

_src = Path(__file__).resolve().parent / "src"
_pkg = next((p for p in sorted(_src.iterdir()) if p.is_dir()), _src)
sys.path.insert(0, str(_pkg))
from core import DISPATCH, TOOLS_META

SERVER_INFO = {"name": "yuanji_agent_stack", "version": "0.1.0"}


def _reply(req_id, result):
    return json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}, ensure_ascii=False)


def _error(req_id, code, message):
    return json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}, ensure_ascii=False)


def handle(req: dict) -> str:
    method = req.get("method", "")
    req_id = req.get("id")
    if method == "initialize":
        return _reply(req_id, {
            "protocolVersion": req.get("params", {}).get("protocolVersion", "2024-11-05"),
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        })
    if method in ("notifications/initialized",):
        return ""
    if method == "tools/list":
        return _reply(req_id, {"tools": [
            {"name": n, "description": m.get("desc", ""), "inputSchema": m.get("schema", {"type": "object", "properties": {}})}
            for n, m in TOOLS_META.items()
        ]})
    if method == "tools/call":
        params = req.get("params", {})
        name = params.get("name")
        if name not in DISPATCH:
            return _error(req_id, -32602, f"unknown tool: {name}")
        try:
            out = DISPATCH[name](**params.get("arguments", {}))
        except TypeError as e:
            return _error(req_id, -32602, str(e))
        return _reply(req_id, {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}]})
    return _error(req_id, -32601, f"method not found: {method}")


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            sys.stdout.write(_error(None, -32700, "parse error") + "\n")
            continue
        out = handle(req)
        if out:
            sys.stdout.write(out + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
