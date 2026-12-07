"""Mutation tests verifying blame traps, stage regression, and storm thresholds flip state."""

from __future__ import annotations

import pytest

from mirror_emotions_eq_weather import WeatherAlert, analyze_emotional_weather, evaluate_nvc_session


def test_mutation_nvc_blame_trap_flips_valid_to_false() -> None:
    clean = evaluate_nvc_session(2, [{"stage": "OBSERVATION", "text": "The PR missed tests"}])
    assert clean.valid_progression is True

    blaming = evaluate_nvc_session(2, [{"stage": "OBSERVATION", "text": "You always break the build"}])
    assert blaming.valid_progression is False
    assert len(blaming.blame_traps) == 1


def test_mutation_nvc_stage_regression_flips_valid_to_false() -> None:
    turns = [
        {"stage": "NEED", "text": "I need clarity"},
        {"stage": "OBSERVATION", "text": "Backwards step"},
    ]
    res = evaluate_nvc_session(2, turns)
    assert res.valid_progression is False


@pytest.mark.parametrize(
    ("valence", "arousal", "expected"),
    [
        (0.5, 0.2, WeatherAlert.CLEAR),
        (-0.1, 0.55, WeatherAlert.BREEZY),
        (-0.5, 0.8, WeatherAlert.STORM_WARNING),
    ],
)
def test_mutation_weather_alert_transitions(valence: float, arousal: float, expected: WeatherAlert) -> None:
    res = analyze_emotional_weather([{"valence": valence, "arousal": arousal}])
    assert res.alert == expected
