"""Mood and quality related models."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class MoodLabel(str, Enum):
    """Supported mood labels for the first M1 iteration."""

    FOCUSED = "focused"
    NEUTRAL = "neutral"
    ANXIOUS = "anxious"
    TIRED = "tired"


@dataclass(slots=True, frozen=True)
class MoodState:
    """Represents a qualitative state and its normalized quality score."""

    label: MoodLabel
    quality_score: int

    def __post_init__(self) -> None:
        if not 0 <= self.quality_score <= 40:
            raise ValueError("quality_score must be between 0 and 40")
