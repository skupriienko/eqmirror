"""Property-based tests for valence-arousal bounds, CAT symmetry, and NVC score bounds."""

from __future__ import annotations

from mirror_emotions_eq_weather import (
    analyze_emotional_weather,
    evaluate_nvc_session,
    measure_cat_accommodation,
)


def test_property_cat_accommodation_is_symmetric() -> None:
    pairs = [
        ("hello world", "hello there"),
        ("quick sync on api", "quick sync on api"),
        ("short", "a much longer utterance with different words"),
    ]
    for a, b in pairs:
        r1 = measure_cat_accommodation(a, b)
        r2 = measure_cat_accommodation(b, a)
        assert r1.convergence_score == r2.convergence_score
        assert r1.classification == r2.classification
        assert 0.0 <= r1.convergence_score <= 1.0


def test_property_weather_mean_within_min_max() -> None:
    readings = [{"valence": -0.4, "arousal": 0.3}, {"valence": 0.6, "arousal": 0.7}]
    res = analyze_emotional_weather(readings)
    assert -0.4 <= res.mean_valence <= 0.6
    assert 0.3 <= res.mean_arousal <= 0.7


def test_property_nvc_deescalation_score_bounded() -> None:
    for players in (2, 3, 4):
        res = evaluate_nvc_session(players, [{"stage": "OBSERVATION", "text": "Factual note"}])
        assert 0.0 <= res.deescalation_score <= 1.0
