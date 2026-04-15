"""Tests for persistence and schema validation."""

from __future__ import annotations

import unittest
from pathlib import Path

from meseq.models.daily_sequence import DailySequence
from meseq.models.mood import MoodLabel, MoodState
from meseq.models.time_segment import TimeSegment
from meseq.storage.repository import SessionRepository
from meseq.storage.schema import SchemaValidator


class StorageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.test_dir = Path.cwd() / ".test-artifacts" / "storage"
        self.test_dir.mkdir(parents=True, exist_ok=True)

    def test_repository_round_trip(self) -> None:
        repository = SessionRepository()
        sequence = DailySequence(
            date="2026-04-15",
            segments=[
                TimeSegment(
                    start_minute=480,
                    end_minute=540,
                    mood=MoodState(MoodLabel.FOCUSED, 38),
                )
            ],
        )

        file_path = self.test_dir / "session.mes"
        repository.save(sequence, file_path)
        restored = repository.load(file_path)

        self.assertEqual(restored.date, "2026-04-15")
        self.assertEqual(len(restored.segments), 1)

    def test_schema_validator_rejects_missing_keys(self) -> None:
        validator = SchemaValidator()
        with self.assertRaises(ValueError):
            validator.validate({"date": "2026-04-15"})

    def test_repository_releases_file_for_follow_up_write(self) -> None:
        repository = SessionRepository()
        sequence = DailySequence(date="2026-04-15")
        file_path = self.test_dir / "cleanup-check.mes"

        repository.save(sequence, file_path)
        _ = repository.load(file_path)

        with file_path.open("w", encoding="utf-8") as file_handle:
            file_handle.write("{}")

        self.assertEqual(file_path.read_text(encoding="utf-8"), "{}")


if __name__ == "__main__":
    unittest.main()
