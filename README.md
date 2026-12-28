# eqmirror

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/eqmirror/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/eqmirror/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

High-pressure incident handoffs and code reviews escalate into blame loops when emotional valence drops and phrasing diverges. `eqmirror` validates Nonviolent Communication (NVC) stage progression, monitors valence/arousal barometric weather alerts, and measures Communication Accommodation Theory (CAT) convergence.

## The Problem Blame Loops in High-Pressure Handoffs

High-pressure incident handoffs and code reviews escalate into blame loops when emotional valence drops and phrasing diverges. `eqmirror` validates Nonviolent Communication (NVC) stage progression, monitors valence/arousal barometric weather alerts, and measures Communication Accommodation Theory (CAT) convergence.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Deterministic `eqmirror` workflows and examples for **Quickstart** are documented below.

### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for eqmirror."""

from eqmirror import (
    analyze_emotional_weather,
    evaluate_nvc_session,
    measure_cat_accommodation,
)


def main() -> None:
    nvc = evaluate_nvc_session(
        player_count=2,
        turns=[
            {"speaker": "A", "stage": "observation", "text": "When the deploy failed at 5pm, I felt anxious."},
            {"speaker": "B", "stage": "need", "text": "I need predictable handoffs before release."},
        ],
    )
    assert nvc.turns_checked == 2

    weather = analyze_emotional_weather(
        [
            {"valence": 0.4, "arousal": 0.3},
            {"valence": -0.3, "arousal": 0.8},
        ]
    )
    assert weather.samples_count == 2

    cat = measure_cat_accommodation("Let us align on the rollback plan.", "Yes, let us align on the rollback steps.")
    assert 0.0 <= cat.convergence_score <= 1.0
    print("eqmirror quickstart passed:", weather.alert.value, cat.classification)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
eqmirror --help
```

Available subcommands: `nvc`, `weather`, `cat`, `selftest`, `version`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "eqmirror": {
      "command": "eqmirror-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `evaluate_nvc_session`, `analyze_emotional_weather`, `measure_cat_accommodation`.
- `models.py` — `NvcSessionResult`, `NvcStage`, `WeatherClimateResult`, `WeatherAlert`, `CatAccommodationResult`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `eqmirror` | `Hume AI` | `GoEmotions` | `EmpatheticDialogues` | `Perspective API` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| NVC stage progression check | Yes (`evaluate_nvc_session`) | No | No | Dialogue corpus only | Toxicity only |
| Valence/arousal weather alerts | Yes (`analyze_emotional_weather`) | Multidimensional prosody/text | 27 emotion labels | Emotion-grounded turns | None |
| CAT accommodation scoring | Yes (`measure_cat_accommodation`) | None | None | None | None |
| Runtime dependencies | Zero (`stdlib` + MCP) | Cloud API SDK | PyTorch / Transformers | Dataset only | Cloud API |
| Stdio MCP server | Yes (`eqmirror-mcp`) | None | None | None | None |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## When NOT to Use

Do not use `eqmirror` for clinical therapy, crisis intervention, or automated HR disciplinary decisions.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
