"""Core engines: Mirror of Emotions NVC, Emotional Weather Station, and CAT Accommodation."""

from __future__ import annotations

import re
from typing import Any

from .models import (
    CatAccommodationResult,
    NvcSessionResult,
    NvcStage,
    WeatherAlert,
    WeatherClimateResult,
)

NVC_FEELINGS_DECK: tuple[str, ...] = (
    "anxious",
    "concerned",
    "curious",
    "frustrated",
    "grateful",
    "hopeful",
    "overwhelmed",
    "relieved",
)

NVC_NEEDS_DECK: tuple[str, ...] = (
    "autonomy",
    "clarity",
    "fairness",
    "predictability",
    "respect",
    "safety",
    "support",
    "trust",
)

_STAGE_ORDER = [NvcStage.OBSERVATION, NvcStage.FEELING, NvcStage.NEED, NvcStage.REQUEST]
_BLAME_TRAP_RE = re.compile(r"\b(you always|you never|your fault|you are lazy|you ruined)\b", re.IGNORECASE)
_TOKEN_RE = re.compile(r"[a-z0-9']+")


def evaluate_nvc_session(player_count: int, turns: list[dict[str, Any]]) -> NvcSessionResult:
    """Validate a 2-4 player NVC card session (OBSERVATION -> FEELING -> NEED -> REQUEST)."""
    if player_count < 2 or player_count > 4:
        raise ValueError("player_count must be between 2 and 4.")
    if not turns:
        return NvcSessionResult(
            player_count=player_count,
            turns_checked=0,
            valid_progression=False,
            deescalation_score=0.0,
            issues=["At least one NVC card turn is required."],
        )

    issues: list[str] = []
    blame_traps: list[str] = []
    last_stage_idx = -1

    for idx, turn in enumerate(turns):
        stage_raw = str(turn.get("stage", "")).strip().upper()
        text = str(turn.get("text", "")).strip()
        try:
            stage = NvcStage(stage_raw)
        except ValueError:
            issues.append(f"Turn {idx}: invalid NVC stage '{stage_raw}'.")
            continue

        stage_idx = _STAGE_ORDER.index(stage)
        if stage_idx < last_stage_idx:
            issues.append(f"Turn {idx}: stage '{stage.value}' regressed after '{_STAGE_ORDER[last_stage_idx].value}'.")
        last_stage_idx = stage_idx

        m = _BLAME_TRAP_RE.search(text)
        if m:
            blame_traps.append(f"Turn {idx}: '{m.group(0)}'")
            issues.append(f"Turn {idx}: blame/evaluation trap '{m.group(0)}' detected.")

    valid = len(issues) == 0
    score = max(0.0, min(1.0, round(1.0 - 0.25 * len(issues), 4)))
    return NvcSessionResult(
        player_count=player_count,
        turns_checked=len(turns),
        valid_progression=valid,
        deescalation_score=score,
        blame_traps=blame_traps,
        issues=issues,
    )


def analyze_emotional_weather(readings: list[dict[str, Any]]) -> WeatherClimateResult:
    """Analyze valence [-1, 1] and arousal [0, 1] wave fronts for barometric stress drops."""
    if not readings:
        raise ValueError("At least one valence/arousal reading is required.")

    valences: list[float] = []
    arousals: list[float] = []
    for idx, r in enumerate(readings):
        v = float(r["valence"])
        a = float(r["arousal"])
        if not -1.0 <= v <= 1.0 or not 0.0 <= a <= 1.0:
            raise ValueError(f"Reading {idx} out of bounds: valence in [-1,1], arousal in [0,1].")
        valences.append(v)
        arousals.append(a)

    mean_v = round(sum(valences) / len(valences), 4)
    mean_a = round(sum(arousals) / len(arousals), 4)
    drop = round(valences[0] - valences[-1], 4) if len(valences) >= 2 else 0.0

    if mean_v <= -0.35 and mean_a >= 0.65:
        alert = WeatherAlert.STORM_WARNING
    elif drop >= 0.45:
        alert = WeatherAlert.BAROMETRIC_DROP
    elif mean_v < 0.1 or mean_a >= 0.5:
        alert = WeatherAlert.BREEZY
    else:
        alert = WeatherAlert.CLEAR

    return WeatherClimateResult(
        samples_count=len(readings),
        mean_valence=mean_v,
        mean_arousal=mean_a,
        barometric_drop=drop,
        alert=alert,
    )


def measure_cat_accommodation(speaker_a: str, speaker_b: str) -> CatAccommodationResult:
    """Measure Communication Accommodation Theory (CAT) lexical and length convergence."""
    toks_a = _TOKEN_RE.findall(speaker_a.lower())
    toks_b = _TOKEN_RE.findall(speaker_b.lower())
    set_a = set(toks_a)
    set_b = set(toks_b)
    union = set_a | set_b
    lexical = len(set_a & set_b) / len(union) if union else 0.0

    len_a = max(1, len(toks_a))
    len_b = max(1, len(toks_b))
    len_ratio = min(len_a, len_b) / max(len_a, len_b) if (toks_a or toks_b) else 0.0

    score = round(0.7 * lexical + 0.3 * len_ratio, 4)
    if score >= 0.60:
        cls = "CONVERGENT"
    elif score >= 0.30:
        cls = "NEUTRAL"
    else:
        cls = "DIVERGENT"

    return CatAccommodationResult(
        convergence_score=score,
        lexical_overlap=round(lexical, 4),
        length_ratio=round(len_ratio, 4),
        classification=cls,
    )
