from pathlib import Path
from collections import defaultdict


def timelines(file):
    grid = []
    with open(file, "r") as f:
        for line in f:
            grid.append(list(line.strip()))

    rows = len(grid)
    cols = len(grid[0])

    ways = defaultdict(int)

    # Find S
    for c in range(cols):
        if grid[0][c] == 'S':
            ways[(1, c)] = 1
            break

    for r in range(1, rows - 1):

        current = [
            (col, count)
            for (row, col), count in ways.items()
            if row == r
        ]

        for c, count in current:

            # Split
            if grid[r + 1][c] == '^':
                if c > 0:
                    ways[(r + 1, c - 1)] += count
                if c + 1 < cols:
                    ways[(r + 1, c + 1)] += count
            # Continue straight
            else:
                ways[(r + 1, c)] += count

    answer = sum(
        count
        for (row, col), count in ways.items()
        if row == rows - 1
    )
    return answer


if __name__ == "__main__":

    file = Path(__file__).parent / ".." / "inputs" / "input7.txt"

    print("Possible paths:", timelines(file))