from pathlib import Path


def remove_paper_recursively(file):
    with open(file, "r") as f:
        grid = [list(line.strip()) for line in f]

    rows = len(grid)
    cols = len(grid[0])

    dr = [-1, -1, -1, 0, 0, 1, 1, 1]
    dc = [-1, 0, 1, -1, 1, -1, 0, 1]

    count = 0
    # This while true actually makes it run over and over as long as something is removed
    while True:
        to_remove = []

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "@":
                    continue

                neighbors = 0

                for i in range(len(dr)):
                    nr = r + dr[i]
                    nc = c + dc[i]

                    if (
                        nr >= 0
                        and nr < rows
                        and nc >= 0
                        and nc < cols
                        and grid[nr][nc] == "@"
                    ):
                        neighbors += 1

                if neighbors < 4:
                    to_remove.append((r, c))

        if not to_remove:
            break

        for r, c in to_remove:
            grid[r][c] = "."
            count += 1

    return count


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / "inputs" / "input4.txt"
    print(remove_paper_recursively(file), "can be removed")
