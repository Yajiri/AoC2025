import unittest
from pathlib import Path
from solution import count_stops
from solution2 import count_passes

file = Path(__file__).parent / ".." / "inputs" / "input1.txt"


class TestDay1(unittest.TestCase):
    def test_answer(self):
        # the comment is only printed if it fails.
        self.assertEqual(
            count_stops(file), 1102, "Day 1 solution returned the wrong answer"
        )
        print(count_stops(file))


class TestDay1_2(unittest.TestCase):
    def test_answer2(self):
        self.assertEqual(count_passes(file), 6175, "Day2 Part2 isn't correct")
        print(count_passes(file))


if __name__ == "__main__":
    unittest.main()
