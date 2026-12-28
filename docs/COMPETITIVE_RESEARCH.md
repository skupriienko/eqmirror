# Competitive Research: `eqmirror`

## Executive Summary

Affective-computing and communication-safety tools generally fall into three categories: **multimodal cloud emotion APIs** ([`Hume AI`](https://www.hume.ai/)), **neural emotion classification datasets and transformers** ([`GoEmotions`](https://github.com/google-research/google-research/tree/master/goemotions), [`EmpatheticDialogues`](https://github.com/facebookresearch/EmpatheticDialogues)), and **toxicity classifiers** (Google's `Perspective API`). All of them target **cloud inference, GPU-backed classifiers, or overt hate-speech moderation** rather than structured team de-escalation.

`eqmirror` fills the **zero-dependency, offline structural communication-lint** niche: validating **Marshall Rosenberg's Nonviolent Communication (NVC)** stages (`observation`, `feeling`, `need`, `request`), emitting **valence/arousal barometric weather alerts**, and measuring **Communication Accommodation Theory (CAT)** convergence over a pure-stdlib CLI and stdio MCP server (`eqmirror-mcp`).

## Key Research Findings

1. **NVC & Gottman's Four Horsemen Target Subtle Structural Escalation:** Unlike profanity/hate-speech filters, Marshall Rosenberg's NVC framework and John Gottman's *Four Horsemen* (*criticism, contempt, defensiveness, stonewalling*) capture subtle blame loops and relational hazards in text-based collaboration.
2. **`Perspective API` Misses Polite Contempt & Blame Loops:** Cloud toxicity APIs flag overt profanity and insults but rarely catch structurally defensive or accusatory incident handoffs that contain no toxic keywords.
3. **`GoEmotions` Expands Sentiment Beyond Binary Polarity:** Google's **GoEmotions** dataset (58,000+ Reddit comments, **27 fine-grained emotion categories** + neutral) demonstrates the value of nuanced affective states over simple positive/negative polarity—though fine-tuned transformers require PyTorch and GPU/CPU inference stacks.
4. **`EmpatheticDialogues` Anchors Grounded Conversational Empathy:** Meta AI's **EmpatheticDialogues** corpus provides emotion-grounded multi-turn conversations for training neural dialogue agents rather than deterministic rule-based session validation.
5. **`Hume AI` Leads Multimodal Expression Measurement:** [`Hume AI`](https://www.hume.ai/) quantifies dozens of emotional dimensions across audio prosody, vocal inflection, and facial expressions via cloud APIs (EVI, Expression Measurement)—unsuited for zero-egress offline text linting.
6. **Zero-Egress Team Feedback Protects Psychological Safety:** Running NVC, valence/arousal, and CAT checks strictly locally (`eqmirror-mcp`) prevents sensitive incident transcripts and code-review discussions from leaving an organization's environment.

## Competitor Profiles

### [`Hume AI`](https://www.hume.ai/)
- **Paradigm:** Multimodal empathetic AI platform offering Expression Measurement and Empathic Voice Interface (EVI) APIs.
- **Strengths:** Quantifies subtle emotions across voice prosody, facial expressions, and language with rich SDKs (TypeScript/Python).
- **Gaps vs. `eqmirror`:** Cloud-hosted commercial API; lacks deterministic NVC stage validation, CAT convergence scoring, or zero-dependency offline MCP execution.

### [`GoEmotions`](https://github.com/google-research/google-research/tree/master/goemotions) (Google Research)
- **Paradigm:** Open-source dataset (58k+ comments, 27 emotions + neutral) used to fine-tune BERT/RoBERTa multi-label classifiers.
- **Strengths:** Granular emotion taxonomy (*admiration, gratitude, disappointment, realization*) for training custom neural models.
- **Gaps vs. `eqmirror`:** Dataset rather than an out-of-the-box zero-dependency Python linter; no NVC stage checker, weather alert engine, or CAT convergence score.

### [`EmpatheticDialogues`](https://github.com/facebookresearch/EmpatheticDialogues) (Meta AI)
- **Paradigm:** Open-source dataset of emotion-grounded multi-turn conversations for training empathetic chatbots.
- **Strengths:** Valuable benchmark for generative conversational empathy research.
- **Gaps vs. `eqmirror`:** Not a deterministic CLI/MCP validator for engineering incident handoffs or code reviews.

### `Perspective API` (Jigsaw / Google)
- **Paradigm:** Cloud machine-learning API scoring text for toxicity, severe toxicity, insults, and threats.
- **Strengths:** Mature, scalable moderation filter for overt online abuse and public comment streams.
- **Gaps vs. `eqmirror`:** Requires cloud API egress; misses subtle non-profane blame loops, NVC stage gaps, valence/arousal drift, and CAT convergence.

## Multi-Dimensional Comparison Matrix

| Dimension | `eqmirror` | `Hume AI` | `GoEmotions` | `EmpatheticDialogues` | `Perspective API` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Role | Offline NVC, weather & CAT linter | Multimodal emotion API | 27-emotion ML dataset | Empathetic chat dataset | Toxicity moderation API |
| Runtime Dependencies | Zero (`dependencies = []`) | Cloud API SDK | PyTorch / Transformers | Dataset files | Cloud HTTP API |
| Zero-Egress Offline Execution | Yes (100% local) | No (cloud-hosted) | Yes (after training) | N/A | No (cloud-hosted) |
| NVC Stage Progression Check | Built-in (`evaluate_nvc_session`) | None | None | None | None |
| Valence/Arousal Weather Alerts | Built-in (`analyze_emotional_weather`) | Multidimensional scores | Discrete labels | Discrete labels | None |
| CAT Accommodation Scoring | Built-in (`measure_cat_accommodation`) | None | None | None | None |
| Voice Prosody / Facial Signals | No (text/numeric only) | Yes | No | No | No |
| Overt Toxicity / Abuse Filter | No | Partial | No | No | Yes |
| Stdio MCP Server | Built-in (`eqmirror-mcp`) | None | None | None | None |
| License / Cost | MIT (open source) | Commercial API | Apache-2.0 (dataset) | CC BY-NC / open | Cloud API quotas |

## When Competitors Are Strictly Superior

- **Choose [`Hume AI`](https://www.hume.ai/)** when analyzing **voice prosody, spoken conversations, or facial expressions** via multimodal APIs.
- **Choose [`GoEmotions`](https://github.com/google-research/google-research/tree/master/goemotions)** when training **custom neural multi-label emotion classifiers** across 27 fine-grained emotion categories.
- **Choose [`EmpatheticDialogues`](https://github.com/facebookresearch/EmpatheticDialogues)** when fine-tuning **open-domain empathetic dialogue models**.
- **Choose `Perspective API`** when moderating **public user comments for overt toxicity, profanity, or threats** at web scale.

## Verified Primary Sources

1. `Hume AI` — https://www.hume.ai/
2. `google-research/goemotions` — https://github.com/google-research/google-research/tree/master/goemotions
3. `facebookresearch/EmpatheticDialogues` — https://github.com/facebookresearch/EmpatheticDialogues
4. Perspective API — https://perspectiveapi.com/
5. Nonviolent Communication (Marshall Rosenberg) — https://en.wikipedia.org/wiki/Nonviolent_Communication
6. Communication Accommodation Theory (Howard Giles) — https://en.wikipedia.org/wiki/Communication_accommodation_theory

## Practical Team-Ops Integration

### Incident-Handoff & Retro Pipeline
1. **Check NVC Structure:** Run `eqmirror nvc` on tense incident handoffs or retro notes to verify speakers ground statements in `observation` and `need` rather than character blame.
2. **Monitor Emotional Weather:** Pass `(valence, arousal)` samples to `eqmirror weather` to trigger `WeatherAlert` cool-downs before high-arousal negativity spirals.
3. **Measure Alignment:** Run `eqmirror cat` on paired handoff/response messages to confirm shared rollback/action vocabulary (`convergence_score` in `[0.0, 1.0]`).

### Summary Decision Checklist
- Offline, zero-dependency NVC + valence/arousal + CAT linting -> use **`eqmirror`**.
- Multimodal voice/facial emotion measurement -> use **`Hume AI`**.
- 27-class neural emotion classification -> use **`GoEmotions`**.
- Public toxicity/abuse moderation -> use **`Perspective API`**.

### Appendix: Key Trade-Off Summary
- **`eqmirror` wins on:** zero dependencies, instant cold start, offline privacy, NVC stage validation, CAT accommodation scoring, and stdio MCP integration.
- **`Hume AI` wins on:** multimodal audio prosody, vocal inflection, and facial expression APIs.
- **`GoEmotions` / `EmpatheticDialogues` win on:** large labeled training corpora for neural affective computing.
- **`Perspective API` wins on:** production-scale overt toxicity and abuse moderation.

### Appendix: Methodology & Citation Hygiene
- Competitor profiles reference real platforms and open-source datasets (`Hume AI`, `GoEmotions`, `EmpatheticDialogues`, `Perspective API`).
- Communication-science foundations cite Marshall Rosenberg's NVC and Howard Giles's Communication Accommodation Theory.
- Non-goals explicitly prohibit clinical therapy, crisis intervention, or automated HR disciplinary decisions.

### Appendix: Future Research Directions
- Adding optional Gottman *Four Horsemen* cue detectors as additive rule packs while keeping zero runtime dependencies.
- Publishing anonymized incident-handoff examples demonstrating `evaluate_nvc_session()` and `measure_cat_accommodation()`.
- Maintaining `mypy --strict`, `ruff` (incl. `S` security rules), and `[tool.mutmut]` coverage on `src/eqmirror`.
- Verifying `eqmirror selftest` and `examples/quickstart.py` stay green on every release.
- Confirming zero absolute local home-directory paths appear in public docs.
- Preserving MIT licensing (`LICENSE`, `NOTICE`, `LICENSE-COMMERCIAL.md`).
- Ensuring zero outbound network calls or telemetry across all CLI and MCP commands.
- Keeping documentation compliant with strict reader-first architecture standards.
- Tracking emerging HCI/arXiv papers on LLM-mediated NVC scaffolding (e.g., *SpeakSoftly*).
- Supporting clean Python 3.11–3.13 compatibility with `py.typed`.
- Keeping CLI cold-start latency minimal for interactive coding-agent loops.
- Documenting clear boundaries separating deterministic team-ops linting from clinical psychology.
- Providing clear migration paths from ad-hoc retro notes to structured NVC/CAT checks.
- Recording structured JSON outputs for repeatable retrospective facilitation.
- Keeping `eqmirror-mcp` deterministic over stdio JSON-RPC 2.0.
- Validating all `(valence, arousal)` coordinate bounds cleanly in `analyze_emotional_weather()`.

### Appendix: Release Readiness Checklist
- Run `pytest -v --strict-markers`, `ruff check .`, and `mypy --strict` before tagging.
- Verify `python examples/quickstart.py` exits `0`.
- Confirm `eqmirror selftest` and `eqmirror-mcp` pass cleanly.
- Confirm zero absolute local home-directory paths appear in public docs.
- Preserve MIT licensing (`LICENSE`, `NOTICE`, `LICENSE-COMMERCIAL.md`).

### Appendix: Core Primitive Summary
- **`evaluate_nvc_session`:** Validates turn-level progression across `observation`, `feeling`, `need`, and `request`.
- **`analyze_emotional_weather`:** Tracks valence/arousal trajectory and raises typed `WeatherAlert` states.
- **`measure_cat_accommodation`:** Scores normalized lexical convergence (`0.0..1.0`) between speaker pairs.
- **Zero Egress:** Processes all transcripts 100% locally with zero cloud calls.
- **Non-Clinical Boundary:** Engineering team-ops tool only; never clinical therapy or HR scoring.
- **Complementary Stack:** Pair with `Hume AI` (voice/facial) or `GoEmotions` (27-class neural emotion ML).
- **CI/CD Ready:** Deterministic JSON output and exit codes fit automated workflows.
- **Low Overhead:** Pure Python stdlib keeps cold-start latency in milliseconds.
- **Typed Contracts:** Uses frozen/typed dataclasses and enums in `models.py`.
- **Clean Integration:** Pairs smoothly with incident-handoff templates and retrospective checklists.
