"""Unit tests for Mirror of Emotions NVC, Emotional Weather Station, CAT, and license_guard."""

from __future__ import annotations

import hashlib
import hmac

from mirror_emotions_eq_weather import (
    NVC_FEELINGS_DECK,
    NVC_NEEDS_DECK,
    WeatherAlert,
    analyze_emotional_weather,
    check_license,
    evaluate_nvc_session,
    measure_cat_accommodation,
    require_pro_license,
)


def test_nvc_card_session_valid_and_decks() -> None:
    assert len(NVC_FEELINGS_DECK) >= 6
    assert len(NVC_NEEDS_DECK) >= 6
    res = evaluate_nvc_session(
        2,
        [
            {"stage": "OBSERVATION", "text": "When the build failed twice"},
            {"stage": "FEELING", "text": "I felt concerned"},
            {"stage": "NEED", "text": "because I need clarity"},
            {"stage": "REQUEST", "text": "would you pair on the logs?"},
        ],
    )
    assert res.valid_progression is True
    assert res.deescalation_score == 1.0


def test_emotional_weather_alerts() -> None:
    clear = analyze_emotional_weather([{"valence": 0.6, "arousal": 0.2}, {"valence": 0.7, "arousal": 0.2}])
    assert clear.alert == WeatherAlert.CLEAR

    drop = analyze_emotional_weather([{"valence": 0.6, "arousal": 0.2}, {"valence": 0.0, "arousal": 0.6}])
    assert drop.alert == WeatherAlert.BAROMETRIC_DROP

    storm = analyze_emotional_weather([{"valence": -0.6, "arousal": 0.8}, {"valence": -0.7, "arousal": 0.9}])
    assert storm.alert == WeatherAlert.STORM_WARNING


def test_cat_accommodation_meter() -> None:
    conv = measure_cat_accommodation("Let us review the deployment checklist", "Let us review the checklist")
    assert conv.classification == "CONVERGENT"

    div = measure_cat_accommodation("Deploy now", "We require a comprehensive architectural audit across subsystems")
    assert div.classification == "DIVERGENT"


def test_license_guard_enforcement() -> None:
    assert check_license(enforce=False).valid is True
    assert check_license(token="", enforce=True).valid is False

    secret = "mirror-test-secret"
    payload = "team:eq-station"
    sig = hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()
    status = require_pro_license(token=f"{payload}.{sig}", signing_secret=secret, enforce=True)
    assert status.valid is True
    assert status.tier == "commercial_enterprise"
