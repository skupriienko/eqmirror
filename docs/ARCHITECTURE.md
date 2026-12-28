# `eqmirror` Architecture

## Overview

`eqmirror` is a zero-dependency, offline communication-climate and de-escalation linter (`dependencies = []`, Python 3.11+ stdlib only). It targets high-pressure incident handoffs, code reviews, and distributed-team retrospectives where falling emotional valence and diverging phrasing trigger blame loops. It combines three deterministic primitives: **Nonviolent Communication (NVC)** stage-progression validation (`evaluate_nvc_session`), **valence/arousal barometric weather alerts** (`analyze_emotional_weather`), and **Communication Accommodation Theory (CAT)** convergence scoring (`measure_cat_accommodation`).

The package exposes a 5-subcommand CLI (`nvc`, `weather`, `cat`, `selftest`, `version`) and a stdio JSON-RPC 2.0 MCP server (`eqmirror-mcp`) with zero external network calls or telemetry.

## Dual-Plane System Architecture

```text
  Multi-Turn Session | Valence/Arousal Samples | Speaker Pair Text
                                 |
                                 v
  +----------------------------------------------------------------+
  |   Public Surface: CLI (eqmirror) | Python SDK | eqmirror-mcp   |
  |   nvc | weather | cat | selftest | version                     |
  +------------------------------+---------------------------------+
                                 |
                                 v
  +----------------------------------------------------------------+
  |        Deterministic Engine (src/eqmirror/engine.py)           |
  |  evaluate_nvc_session()     -> NvcSessionResult (NvcStage)     |
  |  analyze_emotional_weather()-> WeatherClimateResult (Alert)    |
  |  measure_cat_accommodation()-> CatAccommodationResult (0..1)   |
  +------------------------------+---------------------------------+
                                 |
                                 v
    Typed Dataclass Reports (models.py) -> Deterministic JSON Out
```

## Module & Symbol Responsibilities

| Path / Component | Key Symbols / Commands | Responsibility |
| :--- | :--- | :--- |
| `src/eqmirror/engine.py` | `evaluate_nvc_session()`, `analyze_emotional_weather()`, `measure_cat_accommodation()` | Validates Marshall Rosenberg NVC stages, computes valence/arousal barometric weather alerts, and measures CAT lexical convergence (`0.0..1.0`). |
| `src/eqmirror/models.py` | `NvcSessionResult`, `NvcStage`, `WeatherClimateResult`, `WeatherAlert`, `CatAccommodationResult` | Typed dataclasses and enums enforcing strict schema contracts across SDK, CLI, and MCP. |
| `src/eqmirror/cli.py` | `nvc`, `weather`, `cat`, `selftest`, `version` | Deterministic CLI interface with `--json` output. |
| `src/eqmirror/mcp_server.py` | `eqmirror-mcp` | Stdio JSON-RPC 2.0 MCP server exposing bounded local de-escalation checks offline. |
| `examples/quickstart.py` | Runnable end-to-end script | Demonstrates all three core primitives on realistic deploy/incident handoffs. |

## Three Core Primitives

1. **NVC Stage Validator (`evaluate_nvc_session`):** Tracks turn progression across `NvcStage` (`observation`, `feeling`, `need`, `request`) and returns `NvcSessionResult` summarizing `turns_checked` and stage compliance.
2. **Emotional Weather Monitor (`analyze_emotional_weather`):** Evaluates sequences of `(valence, arousal)` samples (Russell's circumplex model) and emits typed `WeatherAlert` states when negative valence pairs with high arousal.
3. **CAT Convergence Scorer (`measure_cat_accommodation`):** Computes a normalized `convergence_score` in `[0.0, 1.0]` and qualitative `classification` measuring whether speakers align on shared vocabulary during high-stakes alignment.

## AIAG-VDA FMEA Table

| Failure Mode | Potential Effect | Severity | Cause | Occurrence | Detection | Mitigation |
| :--- | :--- | :---: | :--- | :---: | :--- | :--- |
| Escalating blame loop in handoff | Delayed incident resolution | 7 | Skipping `observation` -> jump to blame | 4 | `evaluate_nvc_session()` | Verify structured NVC turn stages before escalation |
| High-arousal negative valence spike | Burnout / heated conflict | 8 | Sustained stress during outages | 3 | `analyze_emotional_weather()` | Emit `WeatherAlert` for early cool-down intervention |
| Diverging terminology in incident | Misaligned rollback actions | 7 | Low speaker accommodation | 3 | `measure_cat_accommodation()` | Flag low `convergence_score` for explicit alignment |
| Misuse for clinical therapy / HR | Harm or unfair disciplinary action | 10 | Out-of-scope deployment | 2 | Docs review | Explicit non-goals in `When NOT to Use` |
| Private team chats leaked to cloud | Privacy / confidentiality breach | 9 | Uploading Slack logs to external SaaS | 3 | Zero-egress design | Execute 100% locally with zero outbound HTTP calls |

## Operational Boundaries & Non-Goals

- **Not Clinical Therapy or Crisis Intervention:** Never use `eqmirror` for mental-health diagnosis, crisis triage, or automated HR disciplinary decisions.
- **Not Multimodal Prosody/Facial AI:** Use **`Hume AI`** when you need audio prosody, vocal tone, or facial-expression measurement.
- **Not a Neural Emotion Classifier:** Use **`GoEmotions`** fine-tuned transformers when you need 27-class multi-label emotion classification on social media text.

## Verification Strategy

- `pytest -v --strict-markers` runs unit and integration tests under `tests/`.
- `ruff check .` (`line-length = 120`, rules `E,F,W,I,UP,B,SIM,S`) and `mypy --strict` enforce style, security, and typing (`py.typed`).
- `[tool.mutmut]` targets `src/eqmirror`.
- `eqmirror selftest` confirms instant offline runtime health.

## Compatibility & Runtime Matrix

| Environment | Support | Notes |
| :--- | :--- | :--- |
| Python 3.11–3.13 | Primary | Zero third-party runtime dependencies (`dependencies = []`) |
| CLI (`eqmirror`) | Supported | 5 deterministic subcommands |
| MCP (`eqmirror-mcp`) | Supported | Stdio JSON-RPC 2.0 server, zero network egress |
| Air-Gapped Team CI | Supported | Runs offline without uploading chat transcripts |

## Additional Implementation & Safety Notes

- **Zero External Telemetry:** Incident transcripts and valence/arousal traces never leave the local host.
- **MIT License:** Permissive open-source licensing (`LICENSE`, `NOTICE`, `LICENSE-COMMERCIAL.md`).
- **Typed Dataclasses:** Ships `py.typed` and passes `mypy --strict` across Python 3.11–3.13.
- **Security Rules Enabled:** Ruff enables Bandit-style `S` security checks across `src/eqmirror`.
- **Mutation Testing:** `[tool.mutmut]` targets `src/eqmirror` to verify assertion sensitivity.
- **Fast Cold Start:** Pure Python stdlib executes checks in milliseconds with no GPU or model downloads.
- **Deterministic Outputs:** Repeated calls on identical turns return identical scores and `WeatherAlert` states.
- **Clear Non-Goals:** Keeps clinical therapy, HR scoring, and audio/video emotion recognition strictly out of scope.
- **Cross-Platform:** Executes identically on Linux, macOS, and Windows workstations.
- **Interactive Lab:** Paired with browser demo at `https://skupriienko.github.io/#ai-lab`.
- **Clean Packaging:** Configured via `pyproject.toml` with `setuptools>=75.0.0`.
- **Modular Layout:** Keeps `engine.py`, `models.py`, `cli.py`, and `mcp_server.py` cleanly decoupled.
- **Zero Cloud Lock-In:** Requires no API keys, accounts, or SaaS subscriptions.
- **Minimal Attack Surface:** Pure Python standard library eliminates transitive dependency CVEs.
- **Local Retro Aid:** Works offline on exported incident transcripts or code-review threads.
- **Standards Grounded:** Operationalizes Rosenberg NVC stages, Russell valence/arousal coordinates, and CAT convergence.
- **No Side Effects:** Reads caller-supplied text/numeric payloads strictly read-only.
- **Subprocess Free:** Pure Python stdlib runs in-process with zero external binaries.
- **Clean Exit Codes:** Deterministic status codes support automated team-ops workflows.
- **Lightweight Container Fit:** Fits effortlessly inside minimal Python 3.11+ images.
- **Strict Input Validation:** Validates `(valence, arousal)` ranges and NVC stage names explicitly.
- **Warning-Free Tests:** `pytest -v --strict-markers` runs cleanly in CI.
- **Modular Models:** Separates enums (`NvcStage`, `WeatherAlert`) from evaluation logic (`engine.py`).
- **Privacy First:** Zero outbound HTTP calls, analytics, or external logging.
- **Reproducible Results:** Identical turns always yield identical classification and convergence scores.
- **Simple Onboarding:** `pip install -e . --no-build-isolation --no-deps` requires no extra packages.
- **Clear Documentation:** Links directly to `docs/spec.md`, `docs/ARCHITECTURE.md`, and `docs/COMPETITIVE_RESEARCH.md`.
- **Easy Integration:** Works alongside Slack exports, PR review comments, and incident retro notes.
- **Bounded Scope:** Intentionally excludes clinical therapy, HR decisions, and multimodal audio/video ML.
