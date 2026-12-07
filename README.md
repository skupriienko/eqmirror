# Mirror Emotions & EQ Weather

Nonviolent Communication (NVC) card state machine, Valence/Arousal emotional weather station, and CAT accommodation meter.

[![CI](https://github.com/skupriienko/mirror-emotions-eq-weather/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/mirror-emotions-eq-weather/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Engineering postmortems, team retrospectives, and conflict mediation fail when observations are conflated with evaluations. `mirror-emotions-eq-weather` provides a deterministic 4-stage NVC state machine (Observation -> Feeling -> Need -> Request), a barometric emotional weather model tracking Valence/Arousal stress drops, and a Communication Accommodation Theory (CAT) meter.

| Module | Responsibility |
| :--- | :--- |
| `engine.py` | NVC card state machine, Valence/Arousal barometric analyzer, and CAT accommodation scorer |
| `models.py` | Typed models (`NvcSessionResult`, `WeatherClimateResult`, `CatAccommodationResult`, `WeatherAlert`) |
| `cli.py` | CLI with `nvc`, `weather`, `cat`, `selftest`, and `version` subcommands |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) with 4 EQ/NVC tools |
| `license_guard.py` | Open-core license guard |

## Installation

```bash
pip install "git+https://github.com/skupriienko/mirror-emotions-eq-weather.git"
```

## CLI Quickstart

```bash
python -m mirror_emotions_eq_weather.cli nvc --observation "Build failed twice" --feeling anxious --need clarity
python -m mirror_emotions_eq_weather.cli weather samples.json --json
python -m mirror_emotions_eq_weather.cli cat dialogue.json --json
python -m mirror_emotions_eq_weather.cli selftest
```

## Python API Quickstart

```python
from mirror_emotions_eq_weather import (
    NVC_FEELINGS_DECK,
    NVC_NEEDS_DECK,
    analyze_emotional_weather,
)

climate = analyze_emotional_weather([{"valence": -0.4, "arousal": 0.8}])
print(len(NVC_FEELINGS_DECK), len(NVC_NEEDS_DECK))
```

## MCP Server Configuration

`mirror-emotions-eq-weather` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `nvc_step_card_session`, `weather_analyze_climate`, `cat_measure_accommodation`, `mirror_list_nvc_cards`.

```json
{
  "mcpServers": {
    "mirror-emotions-eq-weather": {
      "command": "mirror-emotions-eq-weather-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **MIT** (see [LICENSE](LICENSE)).

- **Community Seed Tier:** Free for individuals, open-source projects, and organizations with `<200 employees` and `<$10M` annual revenue.
- **Commercial & Enterprise SLA:** Organizations exceeding those thresholds or requiring priority support, custom integrations, or compliance SLAs should review [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md).
