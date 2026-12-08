"""Mirror of Emotions NVC, Emotional Weather Station & CAT Accommodation Engine."""

from .engine import (
    NVC_FEELINGS_DECK,
    NVC_NEEDS_DECK,
    analyze_emotional_weather,
    evaluate_nvc_session,
    measure_cat_accommodation,
)
from .license_guard import LicenseStatus, check_license, require_pro_license
from .models import (
    CatAccommodationResult,
    NvcSessionResult,
    NvcStage,
    WeatherAlert,
    WeatherClimateResult,
)

__all__ = [
    "NVC_FEELINGS_DECK",
    "NVC_NEEDS_DECK",
    "CatAccommodationResult",
    "LicenseStatus",
    "NvcSessionResult",
    "NvcStage",
    "WeatherAlert",
    "WeatherClimateResult",
    "analyze_emotional_weather",
    "check_license",
    "evaluate_nvc_session",
    "measure_cat_accommodation",
    "require_pro_license",
]

__version__ = "1.0.1"
