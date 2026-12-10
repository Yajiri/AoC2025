import unittest
from pathlib import Path
from solution import remove_paper
from solution2 import remove_paper_recursively

file = Path(__file__).parent / ".." / "inputs" / "input4.txt"


class testDay4(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(remove_paper(file), 1587, "This answer is wrong")
        print(remove_paper(file))

    def test_answer2(self):
        self.assertEqual(
            remove_paper_recursively(file), 8946, "This answer isn't correct"
        )
        print(remove_paper_recursively(file))


if __name__ == "__main__":
    unittest.main()
