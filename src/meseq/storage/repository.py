"""Persistence repository for .mes files."""

from __future__ import annotations

import json
from pathlib import Path

from meseq.models.daily_sequence import DailySequence

from .schema import SchemaValidator
from .serializer import SequenceSerializer


class SessionRepository:
    """Reads and writes validated session snapshots."""

    def __init__(self, serializer: SequenceSerializer | None = None, validator: SchemaValidator | None = None) -> None:
        self.serializer = serializer or SequenceSerializer()
        self.validator = validator or SchemaValidator()

    def save(self, sequence: DailySequence, file_path: str | Path) -> Path:
        path = Path(file_path)
        data = self.serializer.serialize(sequence)
        self.validator.validate(data)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file_handle:
            json.dump(data, file_handle, indent=2)
        return path

    def load(self, file_path: str | Path) -> DailySequence:
        path = Path(file_path)
        with path.open("r", encoding="utf-8") as file_handle:
            data = json.load(file_handle)
        self.validator.validate(data)
        return self.serializer.deserialize(data)
