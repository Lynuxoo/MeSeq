"""Conversion helpers between in-memory objects and persisted dictionaries."""

from __future__ import annotations

from dataclasses import asdict

from meseq.models.daily_sequence import DailySequence
from meseq.models.feature_base import BaseFeature
from meseq.models.feature_types import GenericFeature
from meseq.models.mood import MoodLabel, MoodState
from meseq.models.time_segment import TimeSegment


class SequenceSerializer:
    """Serialize and deserialize daily sequence models."""

    def serialize(self, sequence: DailySequence) -> dict[str, object]:
        return {
            "date": sequence.date,
            "segments": [self._serialize_segment(item) for item in sequence.segments],
            "features": [self._serialize_feature(item) for item in sequence.features],
            "metadata": sequence.metadata,
            "schema_version": sequence.schema_version,
        }

    def deserialize(self, data: dict[str, object]) -> DailySequence:
        return DailySequence(
            date=str(data["date"]),
            segments=[self._deserialize_segment(item) for item in data["segments"]],
            features=[self._deserialize_feature(item) for item in data["features"]],
            metadata=dict(data["metadata"]),
            schema_version=str(data["schema_version"]),
        )

    def _serialize_segment(self, segment: TimeSegment) -> dict[str, object]:
        payload = asdict(segment)
        payload["mood"] = {
            "label": segment.mood.label.value,
            "quality_score": segment.mood.quality_score,
        }
        return payload

    def _deserialize_segment(self, data: dict[str, object]) -> TimeSegment:
        mood_data = data["mood"]
        return TimeSegment(
            start_minute=int(data["start_minute"]),
            end_minute=int(data["end_minute"]),
            mood=MoodState(
                label=MoodLabel(str(mood_data["label"])),
                quality_score=int(mood_data["quality_score"]),
            ),
            metadata=dict(data["metadata"]),
        )

    def _serialize_feature(self, feature: BaseFeature) -> dict[str, object]:
        payload = asdict(feature)
        payload["feature_type"] = type(feature).__name__
        return payload

    def _deserialize_feature(self, data: dict[str, object]) -> BaseFeature:
        return GenericFeature(
            feature_id=str(data["feature_id"]),
            label=str(data["label"]),
            start_minute=int(data["start_minute"]),
            end_minute=int(data["end_minute"]),
            style_key=str(data["style_key"]),
            metadata=dict(data["metadata"]),
        )
