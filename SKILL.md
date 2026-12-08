---
name: eqmirror
description: Zero-dependency Mirror of Emotions NVC 2-4 player conflict-deescalation state machine, Emotional Weather Station (valence-arousal & barometric stress drop), and CAT accommodation meter with CLI and MCP 2026-07-28 stdio server.
---

# `eqmirror`

Consolidated emotional-intelligence & conflict-deescalation engine (Open-Core MIT) combining Mirror of Emotions NVC cards, Emotional Weather Station, and Communication Accommodation Theory (CAT).

## CLI Usage

```bash
eqmirror nvc --players 2 --turns path/to/turns.json --json
eqmirror weather path/to/readings.json --json
eqmirror cat --speaker-a "..." --speaker-b "..." --json
eqmirror selftest --json
eqmirror version --json
```

## MCP Server (`2026-07-28` stdio JSON-RPC 2.0)

Start via `eqmirror-mcp` (4 MiB frame guard). Exposed tools:
- `nvc_step_card_session`: Validate 2-4 player NVC Observation/Feeling/Need/Request card progression.
- `weather_analyze_climate`: Compute valence-arousal wave fronts, barometric stress drop, and team climate state.
- `cat_measure_accommodation`: Measure Communication Accommodation Theory lexical & length convergence.
- `mirror_list_nvc_cards`: List canonical NVC Feeling & Need card deck categories.
