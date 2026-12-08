"""Data models for Mirror of Emotions NVC, Emotional Weather Station, and CAT Accommodation."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any


class NvcStage(StrEnum):
    """Nonviolent Communication (NVC) 4-stage card progression."""

    OBSERVATION = "OBSERVATION"
    FEELING = "FEELING"
    NEED = "NEED"
    REQUEST = "REQUEST"


class WeatherAlert(StrEnum):
    """Emotional Weather Station climate classification."""

    CLEAR = "CLEAR"
    BREEZY = "BREEZY"
    BAROMETRIC_DROP = "BAROMETRIC_DROP"
    STORM_WARNING = "STORM_WARNING"


@dataclass(slots=True)
class NvcSessionResult:
    """Result of a 2-4 player Mirror of Emotions NVC card session."""

    player_count: int
    turns_checked: int
    valid_progression: bool
    deescalation_score: float
    blame_traps: list[str] = field(default_factory=list)
    issues: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class WeatherClimateResult:
    """Result of Emotional Weather Station valence-arousal & barometric stress analysis."""

    samples_count: int
    mean_valence: float
    mean_arousal: float
    barometric_drop: float
    alert: WeatherAlert

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["alert"] = self.alert.value
        return data


@dataclass(slots=True)
class CatAccommodationResult:
    """Result of Communication Accommodation Theory (CAT) convergence meter."""

    convergence_score: float
    lexical_overlap: float
    length_ratio: float
    classification: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self, indent: int | None = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)
