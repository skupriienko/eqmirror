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
    assert nvc.turns_checked == 2  # noqa: S101

    weather = analyze_emotional_weather(
        [
            {"valence": 0.4, "arousal": 0.3},
            {"valence": -0.3, "arousal": 0.8},
        ]
    )
    assert weather.samples_count == 2  # noqa: S101

    cat = measure_cat_accommodation("Let us align on the rollback plan.", "Yes, let us align on the rollback steps.")
    assert 0.0 <= cat.convergence_score <= 1.0  # noqa: S101
    print("eqmirror quickstart passed:", weather.alert.value, cat.classification)


if __name__ == "__main__":
    main()
