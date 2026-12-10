import unittest
from pathlib import Path
from solution import trash_compactor
from solution2 import trash_compactor_col

file = Path(__file__).parent / ".." / "inputs" / "input6.txt"


class testDay6(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(trash_compactor(file), 4580995422905, "The answer is wrong")
        print(trash_compactor(file))

    def test_answer(self):
        self.assertEqual(
            trash_compactor_col(file), 10875057285868, "This answer is wrong"
        )
        print(trash_compactor_col(file))


if __name__ == "__main__":
    unittest.main()
