"""Run this file with Python to see a small unittest suite."""

import unittest


def total_qualifying_minutes(durations, minimum=20):
    """Sum durations that meet or exceed the minimum."""
    total = 0
    for minutes in durations:
        if minutes >= minimum:
            total += minutes
    return total


class SessionTests(unittest.TestCase):
    def test_duration_at_minimum(self):
        for duration, expected in [(19, 0), (20, 20), (21, 21)]:
            with self.subTest(duration=duration):
                self.assertEqual(total_qualifying_minutes([duration]), expected)

    def test_empty_input(self):
        self.assertEqual(total_qualifying_minutes([]), 0)

    def test_custom_minimum(self):
        self.assertEqual(total_qualifying_minutes([15, 25, 30], minimum=25), 55)


if __name__ == "__main__":
    unittest.main(verbosity=2)
