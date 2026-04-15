"""Time segment model."""

from __future__ import annotations

from dataclasses import dataclass, field

from .mood import MoodState

MINUTES_PER_DAY = 24 * 60


@dataclass(slots=True)
class TimeSegment:
    """Represents a contiguous time span on the daily ring."""

    start_minute: int
    end_minute: int
    mood: MoodState
    metadata: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not 0 <= self.start_minute < MINUTES_PER_DAY:
            raise ValueError("start_minute must be within a day")
        if not 0 <= self.end_minute < MINUTES_PER_DAY:
            raise ValueError("end_minute must be within a day")

    @property
    def crosses_midnight(self) -> bool:
        return self.end_minute < self.start_minute

    @property
    def duration_minutes(self) -> int:
        if self.crosses_midnight:
            return (MINUTES_PER_DAY - self.start_minute) + self.end_minute
        return self.end_minute - self.start_minute
