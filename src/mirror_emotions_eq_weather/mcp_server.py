"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for mirror-emotions-eq-weather."""

from __future__ import annotations

import json
import sys
from typing import Any, BinaryIO

from .engine import (
    NVC_FEELINGS_DECK,
    NVC_NEEDS_DECK,
    analyze_emotional_weather,
    evaluate_nvc_session,
    measure_cat_accommodation,
)

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB stdio frame guard
SERVER_NAME = "mirror-emotions-eq-weather"
SERVER_VERSION = "1.0.0"

_TOOLS: list[dict[str, Any]] = [
    {
        "name": "nvc_step_card_session",
        "description": "Validate a 2-4 player Mirror of Emotions NVC card progression.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "player_count": {"type": "integer"},
                "turns": {"type": "array", "items": {"type": "object"}},
            },
            "required": ["player_count", "turns"],
        },
    },
    {
        "name": "weather_analyze_climate",
        "description": "Analyze valence-arousal wave fronts and barometric stress drops.",
        "inputSchema": {
            "type": "object",
            "properties": {"readings": {"type": "array", "items": {"type": "object"}}},
            "required": ["readings"],
        },
    },
    {
        "name": "cat_measure_accommodation",
        "description": "Measure Communication Accommodation Theory (CAT) convergence between two speakers.",
        "inputSchema": {
            "type": "object",
            "properties": {"speaker_a": {"type": "string"}, "speaker_b": {"type": "string"}},
            "required": ["speaker_a", "speaker_b"],
        },
    },
    {
        "name": "mirror_list_nvc_cards",
        "description": "List canonical NVC Feelings and Needs card decks.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_result(payload: Any, *, is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "nvc_step_card_session":
        try:
            res = evaluate_nvc_session(int(arguments["player_count"]), list(arguments["turns"]))
        except (KeyError, TypeError, ValueError) as exc:
            return _tool_text_result({"error": str(exc)}, is_error=True)
        return _tool_text_result(res.to_dict(), is_error=not res.valid_progression)

    if name == "weather_analyze_climate":
        try:
            w_res = analyze_emotional_weather(list(arguments["readings"]))
        except (KeyError, TypeError, ValueError) as exc:
            return _tool_text_result({"error": str(exc)}, is_error=True)
        return _tool_text_result(w_res.to_dict())

    if name == "cat_measure_accommodation":
        a = arguments.get("speaker_a")
        b = arguments.get("speaker_b")
        if not isinstance(a, str) or not isinstance(b, str):
            return _tool_text_result({"error": "'speaker_a' and 'speaker_b' must be strings."}, is_error=True)
        return _tool_text_result(measure_cat_accommodation(a, b).to_dict())

    if name == "mirror_list_nvc_cards":
        return _tool_text_result(
            {"feelings": list(NVC_FEELINGS_DECK), "needs": list(NVC_NEEDS_DECK)}
        )

    return _tool_text_result({"error": f"Unknown tool: {name}"}, is_error=True)


def handle_jsonrpc(request: dict[str, Any]) -> dict[str, Any] | None:
    """Process a single MCP JSON-RPC 2.0 request dict and return response dict (or None for notifications)."""
    req_id = request.get("id")
    method = request.get("method")
    if request.get("jsonrpc") != "2.0" or not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Invalid Request: expected jsonrpc='2.0' and string method.")

    params = request.get("params")
    if params is None:
        params_dict: dict[str, Any] = {}
    elif isinstance(params, dict):
        params_dict = params
    else:
        return _jsonrpc_error(req_id, -32602, "Invalid params: expected JSON object.")

    if method == "notifications/initialized" or method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": _TOOLS})

    if method == "tools/call":
        tool_name = params_dict.get("name")
        arguments = params_dict.get("arguments", {})
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tools/call params: expected 'name' and 'arguments' object.")
        if tool_name not in {t["name"] for t in _TOOLS}:
            return _jsonrpc_error(req_id, -32601, f"Tool not found: {tool_name}")
        return _jsonrpc_result(req_id, _dispatch_tool(tool_name, arguments))

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def handle_raw_line(raw_line: bytes) -> bytes | None:
    """Process a single raw UTF-8 JSON-RPC line with strict 4 MiB guard."""
    if len(raw_line) > MAX_MESSAGE_BYTES:
        err = _jsonrpc_error(None, -32600, f"Message exceeds maximum allowed size of {MAX_MESSAGE_BYTES} bytes.")
        return (json.dumps(err) + "\n").encode("utf-8")

    stripped = raw_line.strip()
    if not stripped:
        return None

    try:
        parsed = json.loads(stripped.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        err = _jsonrpc_error(None, -32700, f"Parse error: {exc}")
        return (json.dumps(err) + "\n").encode("utf-8")

    if not isinstance(parsed, dict):
        err = _jsonrpc_error(None, -32600, "Invalid Request: expected JSON object.")
        return (json.dumps(err) + "\n").encode("utf-8")

    resp = handle_jsonrpc(parsed)
    if resp is None:
        return None
    return (json.dumps(resp) + "\n").encode("utf-8")


def serve_stdio(stdin: BinaryIO | None = None, stdout: BinaryIO | None = None) -> int:
    """Run the MCP stdio JSON-RPC 2.0 loop until EOF."""
    in_stream = stdin or sys.stdin.buffer
    out_stream = stdout or sys.stdout.buffer

    while True:
        raw_line = in_stream.readline(MAX_MESSAGE_BYTES + 1)
        if not raw_line:
            break
        if len(raw_line) > MAX_MESSAGE_BYTES and not raw_line.endswith(b"\n"):
            while True:
                chunk = in_stream.read(65536)
                if not chunk or b"\n" in chunk:
                    break
        response_bytes = handle_raw_line(raw_line)
        if response_bytes is not None:
            out_stream.write(response_bytes)
            out_stream.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    """Entrypoint for mirror-emotions-eq-weather-mcp."""
    _ = argv
    return serve_stdio()


if __name__ == "__main__":
    sys.exit(main())
