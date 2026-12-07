"""Integration tests for CLI commands and MCP 2026-07-28 stdio JSON-RPC 2.0 server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from mirror_emotions_eq_weather.cli import main as cli_main
from mirror_emotions_eq_weather.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_cli_end_to_end(tmp_path: Path, capsys: object) -> None:
    turns_path = tmp_path / "turns.json"
    turns_path.write_text(
        json.dumps([{"stage": "OBSERVATION", "text": "PR waited 2 days"}, {"stage": "FEELING", "text": "concerned"}]),
        encoding="utf-8",
    )
    weather_path = tmp_path / "weather.json"
    weather_path.write_text(json.dumps([{"valence": 0.4, "arousal": 0.3}]), encoding="utf-8")

    assert cli_main(["selftest", "--json"]) == 0
    assert cli_main(["version", "--json"]) == 0
    assert cli_main(["nvc", "--players", "2", "--turns", str(turns_path), "--json"]) == 0
    assert cli_main(["weather", str(weather_path), "--json"]) == 0
    assert cli_main(["cat", "--speaker-a", "hello team", "--speaker-b", "hello team", "--json"]) == 0

    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert '"ok": true' in captured.out
    assert '"classification": "CONVERGENT"' in captured.out


def test_mcp_stdio_protocol_and_all_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": MCP_PROTOCOL_VERSION}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "nvc_step_card_session",
                "arguments": {"player_count": 2, "turns": [{"stage": "OBSERVATION", "text": "Factual note"}]},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "weather_analyze_climate",
                "arguments": {"readings": [{"valence": 0.5, "arousal": 0.2}]},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "cat_measure_accommodation",
                "arguments": {"speaker_a": "sync now", "speaker_b": "sync now"},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {"name": "mirror_list_nvc_cards", "arguments": {}},
        },
    ]
    stdin_buf = io.BytesIO(b"".join((json.dumps(r) + "\n").encode("utf-8") for r in requests))
    stdout_buf = io.BytesIO()

    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0

    responses = [json.loads(line) for line in stdout_buf.getvalue().decode("utf-8").splitlines() if line.strip()]
    assert len(responses) == 6
    assert responses[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert len(responses[1]["result"]["tools"]) >= 4
    for tool_resp in responses[2:]:
        assert tool_resp["result"]["isError"] is False
