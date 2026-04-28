from __future__ import annotations

import json
from pathlib import Path


SCORES_FILE = Path(__file__).resolve().parents[2] / "scores.json"


def load_scores() -> dict[int, int]:
    """Loads persisted best quiz scores from disk."""

    if not SCORES_FILE.exists():
        return {}

    try:
        raw_scores = json.loads(SCORES_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}

    if not isinstance(raw_scores, dict):
        return {}

    scores: dict[int, int] = {}
    for topic_index, score in raw_scores.items():
        try:
            normalized_index = int(topic_index)
            normalized_score = int(score)
        except (TypeError, ValueError):
            continue

        scores[normalized_index] = max(0, min(normalized_score, 100))

    return scores


def save_scores(scores: dict[int, int]) -> None:
    """Persists best quiz scores to disk."""

    serialized_scores = {
        str(topic_index): max(0, min(score, 100))
        for topic_index, score in scores.items()
    }
    SCORES_FILE.write_text(
        json.dumps(serialized_scores, indent=2, sort_keys=True),
        encoding="utf-8",
    )


def update_best_score(topic_index: int, score: int) -> int:
    """Stores a score only when it beats the existing best score for that topic."""

    scores = load_scores()
    best_score = max(scores.get(topic_index, 0), max(0, min(score, 100)))
    scores[topic_index] = best_score
    save_scores(scores)
    return best_score
