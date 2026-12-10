import unittest
from pathlib import Path
from solution import main
from solution2 import main_2

file = Path(__file__).parent.parent / "inputs" / "input11.txt"


class TestDay11(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(main(file), 566, "The answer is wrong")
        print(main(file))

    def test_answer_2(self):
        self.assertEqual(main_2(file), 331837854931968, "This answer is wrong")
        print(main_2(file))


if __name__ == "__main__":
    unittest.main()
