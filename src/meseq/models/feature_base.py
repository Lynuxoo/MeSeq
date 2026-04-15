"""Feature abstraction for future annotation types."""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass, field


@dataclass(slots=True)
class BaseFeature(ABC):
    """Base class for any annotated habit feature."""

    feature_id: str
    label: str
    start_minute: int
    end_minute: int
    style_key: str
    metadata: dict[str, str] = field(default_factory=dict)
