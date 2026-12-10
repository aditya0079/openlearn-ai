"""Transparent rubric scoring and feedback helpers."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Criterion:
    name: str
    description: str
    weight: float


def validate_weights(criteria: list[Criterion]) -> None:
    if not criteria:
        raise ValueError("At least one criterion is required.")
    if any(item.weight < 0 for item in criteria):
        raise ValueError("Criterion weights cannot be negative.")
    total = sum(item.weight for item in criteria)
    if total <= 0:
        raise ValueError("The sum of criterion weights must be positive.")


def score_submission(
    criteria: list[Criterion], scores: dict[str, float], max_score: float = 5.0
) -> dict[str, object]:
    """Calculate a weighted score on a 0-100 scale.

    Each criterion score must be between zero and max_score. Weights are
    normalized automatically, so they need not add up to exactly one.
    """
    validate_weights(criteria)
    if max_score <= 0:
        raise ValueError("max_score must be positive.")

    expected = {item.name for item in criteria}
    missing = expected - scores.keys()
    unknown = scores.keys() - expected
    if missing:
        raise ValueError(f"Missing scores for: {', '.join(sorted(missing))}")
    if unknown:
        raise ValueError(f"Unknown criteria: {', '.join(sorted(unknown))}")

    for name, value in scores.items():
        if not 0 <= value <= max_score:
            raise ValueError(f"Score for {name!r} must be between 0 and {max_score}.")

    total_weight = sum(item.weight for item in criteria)
    weighted = sum(
        (scores[item.name] / max_score) * item.weight for item in criteria
    )
    percentage = round((weighted / total_weight) * 100, 2)
    return {
        "score": percentage,
        "max_score": 100,
        "criterion_scores": dict(scores),
        "interpretation": (
            "A structured discussion prompt, not a definitive judgment of ability."
        ),
    }


def feedback_prompt(criterion: str, observed_evidence: str, next_step: str) -> str:
    """Format evidence-led feedback without assigning a learner identity."""
    return (
        f"**{criterion}**\n\n"
        f"- Evidence observed: {observed_evidence.strip()}\n"
        f"- Suggested next step: {next_step.strip()}\n"
    )
