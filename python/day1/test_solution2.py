import unittest
from pathlib import Path
from solution2 import count_stops

file = Path(__file__).parent / ".." / "inputs" / "input1.txt"

class testDay1(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(count_stops(file), 6175, "Day 1 solution is incorrect")
        print(count_stops(file))

if __name__ == "__main__":
    unittest.main()