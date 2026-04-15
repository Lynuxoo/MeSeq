"""High-level orchestration entry point for the M1 core engine."""

from __future__ import annotations

from pathlib import Path

from meseq.models.daily_sequence import DailySequence
from meseq.models.feature_base import BaseFeature
from meseq.models.mood import MoodState
from meseq.models.time_segment import TimeSegment
from meseq.services.session_service import SessionService
from meseq.storage.recovery import RecoveryManager
from meseq.storage.repository import SessionRepository

from .event_bus import EngineEvent, EventBus
from .state_machine import EngineState, EngineStateMachine
from .time_mapper import TimeMapper


class CoreEngine:
    """Primary API surface for the MeSeq M1 domain layer."""

    def __init__(
        self,
        time_mapper: TimeMapper | None = None,
        state_machine: EngineStateMachine | None = None,
        event_bus: EventBus | None = None,
        repository: SessionRepository | None = None,
        recovery_manager: RecoveryManager | None = None,
        session_service: SessionService | None = None,
    ) -> None:
        self.time_mapper = time_mapper or TimeMapper()
        self.state_machine = state_machine or EngineStateMachine()
        self.event_bus = event_bus or EventBus()
        self.repository = repository or SessionRepository()
        self.recovery_manager = recovery_manager or RecoveryManager(self.repository)
        self.session_service = session_service or SessionService()
        self.sequence = self.session_service.create_empty_sequence()
        self._active_segment_start: int | None = None
        self._active_mood: MoodState | None = None

    def start_session(self, start_minute: int, mood: MoodState) -> None:
        self.state_machine.transition_to(EngineState.TRACKING)
        self._active_segment_start = start_minute
        self._active_mood = mood
        self.event_bus.publish(EngineEvent("SessionStarted", {"start_minute": start_minute}))

    def update_mood(self, mood: MoodState) -> None:
        self._active_mood = mood
        self.event_bus.publish(EngineEvent("MoodChanged", {"mood": mood.label.value, "quality_score": mood.quality_score}))

    def add_feature(self, feature: BaseFeature) -> None:
        self.sequence.features.append(feature)
        self.event_bus.publish(EngineEvent("FeatureAdded", {"feature_id": feature.feature_id}))

    def pause_session(self) -> None:
        self.state_machine.transition_to(EngineState.PAUSED)
        self.event_bus.publish(EngineEvent("SessionPaused"))

    def resume_session(self) -> None:
        self.state_machine.transition_to(EngineState.TRACKING)
        self.event_bus.publish(EngineEvent("SessionResumed"))

    def end_session(self, end_minute: int) -> TimeSegment:
        if self._active_segment_start is None or self._active_mood is None:
            raise ValueError("cannot end a session before start_session")
        segment = TimeSegment(
            start_minute=self._active_segment_start,
            end_minute=end_minute,
            mood=self._active_mood,
        )
        self.sequence.segments.append(segment)
        self._active_segment_start = None
        self._active_mood = None
        self.state_machine.transition_to(EngineState.IDLE)
        self.event_bus.publish(EngineEvent("SessionEnded", {"end_minute": end_minute}))
        return segment

    def save(self, file_path: str | Path) -> Path:
        saved_path = self.repository.save(self.sequence, file_path)
        self.event_bus.publish(EngineEvent("SequenceSaved", {"file_path": str(saved_path)}))
        return saved_path

    def restore(self, file_path: str | Path) -> DailySequence | None:
        self.state_machine.transition_to(EngineState.RESTORING)
        restored = self.recovery_manager.restore(file_path)
        if restored is None:
            self.state_machine.transition_to(EngineState.IDLE)
            return None
        self.sequence = restored
        self.state_machine.transition_to(EngineState.IDLE)
        self.event_bus.publish(EngineEvent("SequenceRestored", {"file_path": str(file_path)}))
        return restored

    def get_daily_sequence(self) -> DailySequence:
        return self.sequence

    def get_current_state(self) -> EngineState:
        return self.state_machine.current_state
