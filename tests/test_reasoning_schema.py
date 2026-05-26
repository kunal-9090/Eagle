from __future__ import annotations

import pytest

from libs.schemas.reasoning import ReasoningResult


@pytest.mark.parametrize(
    "confidence, expected_tier",
    [
        (0.49, "low"),
        (0.50, "medium"),
        (0.74, "medium"),
        (0.75, "high"),
        (1.0, "high"),
    ],
)
def test_confidence_tier_boundaries(confidence: float, expected_tier: str) -> None:
    result = ReasoningResult(track_id=1, label="Suspicious", confidence=confidence, reason="test")

    assert result.confidence_tier == expected_tier


def test_is_actionable_and_json_dump() -> None:
    cases = [
        ("Suspicious", 0.65, True),
        ("Suspicious", 0.64, False),
        ("Normal", 0.99, False),
        ("Normal", 0.65, False),
    ]

    for label, confidence, expected_actionable in cases:
        result = ReasoningResult(track_id=1, label=label, confidence=confidence, reason="test")
        payload = result.model_dump(mode="json")

        assert result.is_actionable is expected_actionable
        assert payload["confidence_tier"] == result.confidence_tier
        assert payload["is_actionable"] is expected_actionable
