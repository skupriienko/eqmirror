# eqmirror Technical Specification

**Package:** `eqmirror` (`eqmirror`) · **Version:** `1.0.1`

## Problem Statement

High-stress engineering handoffs escalate into blame loops when emotional valence drops and communication stops converging.

## Architecture & Modules

- `engine.py` — `evaluate_nvc_session`, `analyze_emotional_weather`, `measure_cat_accommodation`.
- `models.py` — `NvcSessionResult`, `NvcStage`, `WeatherClimateResult`, `WeatherAlert`, `CatAccommodationResult`.

## Invariants & Verification

- CAT accommodation convergence score is bounded in `[0.0, 1.0]`.
- NVC evaluator flags blame traps deterministically.
