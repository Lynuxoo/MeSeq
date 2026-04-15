"""Application service helpers for session lifecycle operations."""

from __future__ import annotations

from datetime import date

from meseq.models.daily_sequence import DailySequence


class SessionService:
    """Creates daily sequence instances with consistent defaults."""

    def create_empty_sequence(self, for_date: date | None = None) -> DailySequence:
        target_date = for_date or date.today()
        return DailySequence(date=target_date.isoformat())
