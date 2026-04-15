"""Tests for engine state transitions."""

from __future__ import annotations

import unittest

from meseq.engine.state_machine import EngineState, EngineStateMachine


class EngineStateMachineTests(unittest.TestCase):
    def test_valid_transition_to_tracking(self) -> None:
        machine = EngineStateMachine()
        self.assertEqual(machine.transition_to(EngineState.TRACKING), EngineState.TRACKING)

    def test_invalid_transition_raises(self) -> None:
        machine = EngineStateMachine()
        with self.assertRaises(ValueError):
            machine.transition_to(EngineState.PAUSED)


if __name__ == "__main__":
    unittest.main()
