import unittest
from pathlib import Path
from solution import red_tile_area
from solution2 import (
    red_tile_area_2,
    read_red_tiles,
    connect_red_tiles,
    fill_green_tiles,
)

file = Path(__file__).parent.parent / "inputs" / "input9.txt"


class TestDay9(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(red_tile_area(file), 4759420470, "This answer is wrong")
        print(red_tile_area(file))

    def test_answer2(self):
        red_tiles = read_red_tiles(file)
        green_tiles = connect_red_tiles(red_tiles)
        green_tiles = fill_green_tiles(red_tiles, green_tiles)
        result = red_tile_area_2(red_tiles, green_tiles)
        self.assertEqual(result, 1603439684, "This answer is wrong")
        print(result)


if __name__ == "__main__":
    unittest.main()
