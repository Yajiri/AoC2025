import unittest
from pathlib import Path
from solution import junction_boxes
from solution2 import last_junction_boxes

file = Path(__file__).parent / ".." / "inputs" / "input8.txt"


class TestDay8(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(junction_boxes(file), 57564, "The answer is wrong")
        print(junction_boxes(file))

    def test_answer2(self):
        self.assertEqual(last_junction_boxes(file), 133296744, "The answer is wrong")
        print(last_junction_boxes(file))


if __name__ == "__main__":
    unittest.main()
