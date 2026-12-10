import unittest
from pathlib import Path
from solution import invalid_ids
from solution2 import invalid_ids_partitioned

file = Path(__file__).parent / ".." / "inputs" / "input2.txt"


class testDay2(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(invalid_ids(file), 56660955519, "The answer is wrong")
        print(
            "The total sum is:", invalid_ids(file)
        )  # just here to see what the acctual answer is

    def test_answer2(self):
        self.assertEqual(
            invalid_ids_partitioned(file), 79183223243, "This answer is wrong"
        )
        print("The sum of the second test is:", invalid_ids_partitioned(file))


if __name__ == "__main__":
    unittest.main()
