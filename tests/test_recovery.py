"""Tests for recovery flow."""

from __future__ import annotations

import unittest
from pathlib import Path

from meseq.models.daily_sequence import DailySequence
from meseq.storage.recovery import RecoveryManager
from meseq.storage.repository import SessionRepository


class RecoveryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.test_dir = Path.cwd() / ".test-artifacts" / "recovery"
        self.test_dir.mkdir(parents=True, exist_ok=True)

    def test_restore_returns_none_for_missing_snapshot(self) -> None:
        manager = RecoveryManager()
        self.assertIsNone(manager.restore("missing.mes"))

    def test_restore_reads_existing_snapshot(self) -> None:
        repository = SessionRepository()
        manager = RecoveryManager(repository)
        sequence = DailySequence(date="2026-04-15")

        file_path = self.test_dir / "autosave.mes"
        repository.save(sequence, file_path)
        restored = manager.restore(file_path)

        self.assertIsNotNone(restored)
        assert restored is not None
        self.assertEqual(restored.date, "2026-04-15")


if __name__ == "__main__":
    unittest.main()
