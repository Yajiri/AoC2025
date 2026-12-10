import unittest
from pathlib import Path
from solution import largest_numbers
from solution2 import largest_12_numbers

file = Path(__file__).parent / ".." / "inputs" / "input3.txt"


class testDay3(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(largest_numbers(file), 16927, "The answer is wrong")
        print(largest_numbers(file))

    def test_answer2(self):
        self.assertEqual(
            largest_12_numbers(file), 167384358365132, "The answer is wrong"
        )
        print(largest_12_numbers(file))


if __name__ == "__main__":
    unittest.main()
