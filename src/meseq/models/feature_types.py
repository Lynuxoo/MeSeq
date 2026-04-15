"""Concrete feature definitions for common habits."""

from __future__ import annotations

from dataclasses import dataclass

from .feature_base import BaseFeature


@dataclass(slots=True)
class ReadingFeature(BaseFeature):
    """Represents a reading activity."""


@dataclass(slots=True)
class ExerciseFeature(BaseFeature):
    """Represents an exercise activity."""


@dataclass(slots=True)
class BreakFeature(BaseFeature):
    """Represents an intentional break or idle activity."""


@dataclass(slots=True)
class GenericFeature(BaseFeature):
    """Fallback feature used when no specific subclass is available."""
