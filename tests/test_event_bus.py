"""Tests for the event bus."""

from __future__ import annotations

import unittest

from meseq.engine.event_bus import EngineEvent, EventBus


class EventBusTests(unittest.TestCase):
    def test_subscribed_handler_receives_event(self) -> None:
        bus = EventBus()
        received: list[str] = []

        def handler(event: EngineEvent) -> None:
            received.append(event.name)

        bus.subscribe("SequenceSaved", handler)
        bus.publish(EngineEvent("SequenceSaved"))

        self.assertEqual(received, ["SequenceSaved"])


if __name__ == "__main__":
    unittest.main()
