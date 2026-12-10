import unittest
from pathlib import Path
from solution import main
from solution2 import main2

file = Path(__file__).parent.parent / "inputs" / "input10.txt"


class TestDay10(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(main(file), 417, "This answer is wrong")
        print(main(file))

    def test_answer2(self):
        self.assertEqual(main2(file, 16765, "This answer is wrong"))
        print(main2(file))


if __name__ == "__main__":
    unittest.main()
