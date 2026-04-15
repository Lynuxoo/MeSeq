"""Automatic recovery flow for the last successful snapshot."""

from __future__ import annotations

from pathlib import Path

from meseq.models.daily_sequence import DailySequence

from .repository import SessionRepository


class RecoveryManager:
    """Restores state from a saved snapshot when possible."""

    def __init__(self, repository: SessionRepository | None = None) -> None:
        self.repository = repository or SessionRepository()

    def restore(self, file_path: str | Path) -> DailySequence | None:
        path = Path(file_path)
        if not path.exists():
            return None
        return self.repository.load(path)
