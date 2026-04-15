"""Schema validation for persisted sequence files."""

from __future__ import annotations


class SchemaValidator:
    """Validates the minimal JSON contract used by M1 persistence."""

    REQUIRED_TOP_LEVEL_KEYS = {"date", "segments", "features", "metadata", "schema_version"}

    def validate(self, data: dict[str, object]) -> None:
        missing_keys = self.REQUIRED_TOP_LEVEL_KEYS.difference(data)
        if missing_keys:
            raise ValueError(f"missing required keys: {sorted(missing_keys)}")

        segments = data["segments"]
        features = data["features"]
        metadata = data["metadata"]

        if not isinstance(segments, list):
            raise ValueError("segments must be a list")
        if not isinstance(features, list):
            raise ValueError("features must be a list")
        if not isinstance(metadata, dict):
            raise ValueError("metadata must be a dictionary")

        for segment in segments:
            self._validate_segment(segment)

        for feature in features:
            self._validate_feature(feature)

    def _validate_segment(self, segment: object) -> None:
        if not isinstance(segment, dict):
            raise ValueError("segment must be a dictionary")
        required = {"start_minute", "end_minute", "mood", "metadata"}
        missing = required.difference(segment)
        if missing:
            raise ValueError(f"segment missing keys: {sorted(missing)}")

    def _validate_feature(self, feature: object) -> None:
        if not isinstance(feature, dict):
            raise ValueError("feature must be a dictionary")
        required = {"feature_id", "label", "start_minute", "end_minute", "style_key", "metadata"}
        missing = required.difference(feature)
        if missing:
            raise ValueError(f"feature missing keys: {sorted(missing)}")
