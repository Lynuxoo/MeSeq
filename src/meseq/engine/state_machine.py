"""Engine state management for M1."""

from __future__ import annotations

from enum import Enum


class EngineState(str, Enum):
    """Supported engine states."""

    IDLE = "idle"
    TRACKING = "tracking"
    PAUSED = "paused"
    RESTORING = "restoring"
    ERROR = "error"


class EngineStateMachine:
    """Small explicit state machine guarding core session transitions."""

    _ALLOWED_TRANSITIONS: dict[EngineState, set[EngineState]] = {
        EngineState.IDLE: {EngineState.TRACKING, EngineState.RESTORING, EngineState.ERROR},
        EngineState.TRACKING: {EngineState.PAUSED, EngineState.IDLE, EngineState.ERROR},
        EngineState.PAUSED: {EngineState.TRACKING, EngineState.IDLE, EngineState.ERROR},
        EngineState.RESTORING: {EngineState.IDLE, EngineState.TRACKING, EngineState.ERROR},
        EngineState.ERROR: {EngineState.IDLE},
    }

    def __init__(self) -> None:
        self._state = EngineState.IDLE

    @property
    def current_state(self) -> EngineState:
        return self._state

    def transition_to(self, new_state: EngineState) -> EngineState:
        if new_state == self._state:
            return self._state
        allowed = self._ALLOWED_TRANSITIONS[self._state]
        if new_state not in allowed:
            raise ValueError(f"invalid transition from {self._state} to {new_state}")
        self._state = new_state
        return self._state
