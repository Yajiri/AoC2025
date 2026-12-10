import unittest
from pathlib import Path
from solution import fresh_items
from solution2 import fresh_span

file = file = Path(__file__).parent / ".." / "inputs" / "input5.txt"


class testDay5(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(fresh_items(file), 607, "The answer is wrong")
        print(fresh_items(file))

    def test_answer2(self):
        self.assertEqual(fresh_span(file), 342433357244012, "The answer is wrong")
        print(fresh_span(file))


if __name__ == "__main__":
    unittest.main()
