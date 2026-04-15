"""Time and angle conversion logic."""

from __future__ import annotations

from dataclasses import dataclass

MINUTES_PER_DAY = 24 * 60
DEGREES_PER_DAY = 360.0


@dataclass(slots=True, frozen=True)
class ArcSpan:
    """Normalized ring span generated from a time interval."""

    start_angle: float
    end_angle: float
    crosses_zero: bool


class TimeMapper:
    """Maps daily time values to a 360 degree circular space."""

    def __init__(self, zero_angle_offset: float = -90.0) -> None:
        self.zero_angle_offset = zero_angle_offset

    def minute_to_angle(self, minute_of_day: int) -> float:
        """Convert a minute index to an absolute angle."""
        if not 0 <= minute_of_day < MINUTES_PER_DAY:
            raise ValueError("minute_of_day must be within [0, 1440)")
        base_angle = (minute_of_day / MINUTES_PER_DAY) * DEGREES_PER_DAY
        return (base_angle + self.zero_angle_offset) % DEGREES_PER_DAY

    def angle_to_minute(self, angle: float) -> int:
        """Convert an angle back to the nearest minute index."""
        normalized = (angle - self.zero_angle_offset) % DEGREES_PER_DAY
        minute = round((normalized / DEGREES_PER_DAY) * MINUTES_PER_DAY)
        return minute % MINUTES_PER_DAY

    def segment_to_arc(self, start_minute: int, end_minute: int) -> ArcSpan:
        """Map a time segment to a normalized arc span."""
        start_angle = self.minute_to_angle(start_minute)
        end_angle = self.minute_to_angle(end_minute)
        return ArcSpan(
            start_angle=start_angle,
            end_angle=end_angle,
            crosses_zero=end_minute < start_minute,
        )
