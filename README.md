# Mirror of Emotions & EQ Weather (`mirror-emotions-eq-weather`)

[![OSS License](https://img.shields.io/static/v1?label=OSS%20License&message=MIT&color=blue)](LICENSE)
[![Commercial License](https://img.shields.io/static/v1?label=Commercial&message=Enterprise&color=purple)](LICENSE-COMMERCIAL.md)
[![Python](https://img.shields.io/static/v1?label=Python&message=3.11%2B&color=blue)](pyproject.toml)

Zero-dependency emotional-intelligence & conflict-deescalation engine (**Open-Core MIT**) combining 3 BWI ideas:

1. **Mirror of Emotions (NVC Card State Machine)**: 2–4 player conflict-deescalation game enforcing Nonviolent Communication stages (`OBSERVATION` -> `FEELING` -> `NEED` -> `REQUEST`) and detecting blame/evaluation traps.
2. **Emotional Weather Station**: Continuous valence (`[-1, +1]`) and arousal (`[0, 1]`) wave fronts, barometric stress-drop detection, and team climate classification (`CLEAR`, `BREEZY`, `BAROMETRIC_DROP`, `STORM_WARNING`).
3. **CAT Accommodation Meter**: Communication Accommodation Theory lexical/length convergence scoring (`CONVERGENT`, `NEUTRAL`, `DIVERGENT`).

## Quickstart

```bash
mirror-emotions-eq-weather selftest --json
mirror-emotions-eq-weather version --json
mirror-emotions-eq-weather-mcp
```
