"""Fuzz tests for emotional weather, CAT accommodation, and MCP 4 MiB stdio guard."""

from __future__ import annotations

import random

from mirror_emotions_eq_weather import analyze_emotional_weather, measure_cat_accommodation
from mirror_emotions_eq_weather.mcp_server import MAX_MESSAGE_BYTES, handle_raw_line


def test_fuzz_weather_and_cat_never_crash() -> None:
    rng = random.Random(46)  # noqa: S311
    for _ in range(50):
        readings = [
            {"valence": rng.uniform(-1.0, 1.0), "arousal": rng.uniform(0.0, 1.0)}
            for _ in range(rng.randint(1, 10))
        ]
        res = analyze_emotional_weather(readings)
        assert -1.0 <= res.mean_valence <= 1.0

    words = ["sync", "api", "latency", "help", "clear", "team", ""]
    for _ in range(50):
        a = " ".join(rng.choice(words) for _ in range(rng.randint(0, 8)))
        b = " ".join(rng.choice(words) for _ in range(rng.randint(0, 8)))
        c = measure_cat_accommodation(a, b)
        assert 0.0 <= c.convergence_score <= 1.0


def test_fuzz_mcp_4mib_guard_and_bad_json() -> None:
    oversized = b'{"jsonrpc":"2.0","id":1,"method":"ping","params":{"pad":"' + (b"x" * MAX_MESSAGE_BYTES) + b'"}}\n'
    resp = handle_raw_line(oversized)
    assert resp is not None
    assert b"-32600" in resp

    for bad in (b"{broken\n", b"\xff\xfe\n", b"[1,2]\n", b'{"jsonrpc":"1.0"}\n'):
        out = handle_raw_line(bad)
        assert out is not None
        assert b'"error"' in out
