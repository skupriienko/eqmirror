---
name: mirror-emotions-eq-weather
description: Zero-dependency Mirror of Emotions NVC 2-4 player conflict-deescalation state machine, Emotional Weather Station (valence-arousal & barometric stress drop), and CAT accommodation meter with CLI and MCP 2026-07-28 stdio server.
---

# `mirror-emotions-eq-weather`

Consolidated emotional-intelligence & conflict-deescalation engine (Open-Core MIT) combining Mirror of Emotions NVC cards, Emotional Weather Station, and Communication Accommodation Theory (CAT).

## CLI Usage

```bash
mirror-emotions-eq-weather nvc --players 2 --turns path/to/turns.json --json
mirror-emotions-eq-weather weather path/to/readings.json --json
mirror-emotions-eq-weather cat --speaker-a "..." --speaker-b "..." --json
mirror-emotions-eq-weather selftest --json
mirror-emotions-eq-weather version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `mirror-emotions-eq-weather-mcp` (4 MiB frame guard). Exposed tools:
- `nvc_step_card_session`: Validate 2-4 player NVC Observation/Feeling/Need/Request card progression.
- `weather_analyze_climate`: Compute valence-arousal wave fronts, barometric stress drop, and team climate state.
- `cat_measure_accommodation`: Measure Communication Accommodation Theory lexical & length convergence.
- `mirror_list_nvc_cards`: List canonical NVC Feeling & Need card deck categories.
