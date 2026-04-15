"""Tests for time-angle conversion rules."""

from __future__ import annotations

import unittest

from meseq.engine.time_mapper import TimeMapper


class TimeMapperTests(unittest.TestCase):
    def test_minute_to_angle_uses_top_of_ring_as_midnight(self) -> None:
        mapper = TimeMapper()
        self.assertEqual(mapper.minute_to_angle(0), 270.0)

    def test_angle_to_minute_round_trip(self) -> None:
        mapper = TimeMapper()
        self.assertEqual(mapper.angle_to_minute(mapper.minute_to_angle(615)), 615)

    def test_cross_midnight_segment_sets_flag(self) -> None:
        mapper = TimeMapper()
        arc = mapper.segment_to_arc(1380, 60)
        self.assertTrue(arc.crosses_zero)


if __name__ == "__main__":
    unittest.main()
