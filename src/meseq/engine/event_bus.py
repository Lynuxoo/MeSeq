"""Lightweight event bus used to decouple the engine from future UI layers."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Callable, DefaultDict

EventHandler = Callable[["EngineEvent"], None]


@dataclass(slots=True, frozen=True)
class EngineEvent:
    """Immutable event emitted by the core engine."""

    name: str
    payload: dict[str, object] = field(default_factory=dict)


class EventBus:
    """Simple in-process publish-subscribe bus."""

    def __init__(self) -> None:
        self._handlers: DefaultDict[str, list[EventHandler]] = defaultdict(list)

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        self._handlers[event_name].append(handler)

    def publish(self, event: EngineEvent) -> None:
        for handler in self._handlers[event.name]:
            handler(event)
