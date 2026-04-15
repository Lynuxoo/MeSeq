"""Aggregate model for one day's tracked data."""

from __future__ import annotations

from dataclasses import dataclass, field

from .feature_base import BaseFeature
from .time_segment import TimeSegment


@dataclass(slots=True)
class DailySequence:
    """Full sequence state for one logical day."""

    date: str
    segments: list[TimeSegment] = field(default_factory=list)
    features: list[BaseFeature] = field(default_factory=list)
    metadata: dict[str, str] = field(default_factory=dict)
    schema_version: str = "1.0"
