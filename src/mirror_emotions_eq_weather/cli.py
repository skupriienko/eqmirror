"""CLI entrypoint for mirror-emotions-eq-weather."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .engine import analyze_emotional_weather, evaluate_nvc_session, measure_cat_accommodation
from .license_guard import check_license
from .models import WeatherAlert

VERSION = "1.0.0"


def _run_selftest() -> dict[str, Any]:
    nvc_ok = evaluate_nvc_session(
        2,
        [
            {"stage": "OBSERVATION", "text": "When the PR waited 3 days"},
            {"stage": "FEELING", "text": "I felt anxious"},
            {"stage": "NEED", "text": "because I need predictability"},
            {"stage": "REQUEST", "text": "would you review it before noon?"},
        ],
    ).valid_progression
    weather_ok = (
        analyze_emotional_weather([{"valence": 0.6, "arousal": 0.2}, {"valence": -0.1, "arousal": 0.7}]).alert
        == WeatherAlert.BAROMETRIC_DROP
    )
    cat_res = measure_cat_accommodation("Let us review the deployment checklist", "Let us review the checklist")
    cat_ok = cat_res.classification == "CONVERGENT"
    all_ok = nvc_ok and weather_ok and cat_ok
    return {
        "ok": all_ok,
        "checks": {"nvc_progression": nvc_ok, "weather_barometric_drop": weather_ok, "cat_convergence": cat_ok},
        "version": VERSION,
    }


def main(argv: list[str] | None = None) -> int:
    """Run the Mirror of Emotions & EQ Weather CLI."""
    parser = argparse.ArgumentParser(
        prog="mirror-emotions-eq-weather",
        description="Mirror of Emotions NVC, Emotional Weather Station & CAT Accommodation",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_nvc = sub.add_parser("nvc", help="Validate an NVC card session JSON file")
    p_nvc.add_argument("--players", type=int, default=2)
    p_nvc.add_argument("--turns", required=True, type=Path)
    p_nvc.add_argument("--json", action="store_true")

    p_w = sub.add_parser("weather", help="Analyze valence/arousal readings JSON file")
    p_w.add_argument("json_path", type=Path)
    p_w.add_argument("--json", action="store_true")

    p_cat = sub.add_parser("cat", help="Measure CAT accommodation between two utterances")
    p_cat.add_argument("--speaker-a", required=True, type=str)
    p_cat.add_argument("--speaker-b", required=True, type=str)
    p_cat.add_argument("--json", action="store_true")

    p_st = sub.add_parser("selftest", help="Run built-in deterministic self-test")
    p_st.add_argument("--json", action="store_true")

    p_ver = sub.add_parser("version", help="Show version and license status")
    p_ver.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)

    if args.command == "nvc":
        turns = json.loads(args.turns.read_text(encoding="utf-8"))
        res = evaluate_nvc_session(args.players, turns)
        print(json.dumps(res.to_dict(), indent=2))
        return 0 if res.valid_progression else 1

    if args.command == "weather":
        readings = json.loads(args.json_path.read_text(encoding="utf-8"))
        w_res = analyze_emotional_weather(readings)
        print(json.dumps(w_res.to_dict(), indent=2))
        return 0

    if args.command == "cat":
        c_res = measure_cat_accommodation(args.speaker_a, args.speaker_b)
        print(c_res.to_json(indent=2))
        return 0

    if args.command == "selftest":
        st = _run_selftest()
        print(json.dumps(st, indent=2))
        return 0 if st["ok"] else 1

    if args.command == "version":
        lic = check_license()
        payload = {"name": "mirror-emotions-eq-weather", "version": VERSION, "license": lic.to_dict()}
        print(json.dumps(payload, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
