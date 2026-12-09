from pathlib import Path
from collections import deque

def read_red_tiles(file):
    red_tiles = []

    with open(file, "r") as f:
        for line in f:
            line = line.strip()

            red_tile_row, red_tile_col = map(int, line.split(","))
            red_tiles.append((red_tile_row, red_tile_col))

    return red_tiles

def connect_red_tiles(red_tiles):
    #Store boundary segments instead of individual green tiles. This is to increase the computational speed 
    green_tiles = []

    for i in range(len(red_tiles)):
        x1, y1 = red_tiles[i]
        x2, y2 = red_tiles[(i + 1) % len(red_tiles)]

        if x1 == x2 or y1 == y2:
            green_tiles.append(((x1, y1), (x2, y2)))
        else:
            raise ValueError("Consecutive red tiles must share an x or y coordinate")

    return green_tiles

def fill_green_tiles(red_tiles, green_tiles):
    #Compress the coordinates.
    #Include coordinates immediately before and after each red tile. This preserves the boundaries of the original tile grid.
    #Required since the grid is massive
    xs = sorted(set(
        value
        for x, y in red_tiles
        for value in (x - 1, x, x + 1)
    ))

    ys = sorted(set(
        value
        for x, y in red_tiles
        for value in (y - 1, y, y + 1)
    ))

    x_index = {x: i for i, x in enumerate(xs)}
    y_index = {y: i for i, y in enumerate(ys)}

    #The compressed grid stores only boundary and interior information.
    #0 = unknown, 1 = boundary, 2 = outside, 3 = inside
    grid = [[0] * len(ys) for _ in range(len(xs))]

    #Mark every red tile.
    for x, y in red_tiles:
        grid[x_index[x]][y_index[y]] = 1

    #Mark the connected boundary segments.
    for (x1, y1), (x2, y2) in green_tiles:
        if x1 == x2:
            x = x_index[x1]

            for y in range(
                min(y_index[y1], y_index[y2]),
                max(y_index[y1], y_index[y2]) + 1
            ):
                grid[x][y] = 1

        elif y1 == y2:
            y = y_index[y1]

            for x in range(
                min(x_index[x1], x_index[x2]),
                max(x_index[x1], x_index[x2]) + 1
            ):
                grid[x][y] = 1

    #Flood fill the compressed grid instead of the original.
    queue = deque([(0, 0)])
    grid[0][0] = 2

    while queue:
        x, y = queue.popleft()

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < len(xs) and 0 <= ny < len(ys):
                if grid[nx][ny] == 0:
                    grid[nx][ny] = 2
                    queue.append((nx, ny))

    #Everything not reachable from outside is green.
    for x in range(len(xs)):
        for y in range(len(ys)):
            if grid[x][y] == 0:
                grid[x][y] = 3

    return grid, xs, ys, x_index, y_index

def red_tile_area_2(red_tiles, green_tiles):
    largest = 0

    #green_tiles now contains our compressed grid information.
    grid, xs, ys, x_index, y_index = green_tiles

    #Build a prefix sum of invalid cells.
    #This lets us check an entire rectangle without visiting every tile.
    rows = len(xs)
    cols = len(ys)

    prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

    for x in range(rows):
        for y in range(cols):
            invalid = 1 if grid[x][y] == 2 else 0

            prefix[x + 1][y + 1] = (
                invalid
                + prefix[x][y + 1]
                + prefix[x + 1][y]
                - prefix[x][y]
            )

    for i in range(len(red_tiles)):
        for j in range(i + 1, len(red_tiles)):
            dx = abs(red_tiles[i][0] - red_tiles[j][0]) + 1
            dy = abs(red_tiles[i][1] - red_tiles[j][1]) + 1
            area = dx * dy

            #Again speeding up the computation by removing smaller ones without going through the extra steps
            if area <= largest:
                continue

            #Convert the original coordinates to compressed indices.
            x1 = x_index[min(red_tiles[i][0], red_tiles[j][0])]
            x2 = x_index[max(red_tiles[i][0], red_tiles[j][0])]

            y1 = y_index[min(red_tiles[i][1], red_tiles[j][1])]
            y2 = y_index[max(red_tiles[i][1], red_tiles[j][1])]

            #Count invalid compressed cells inside the rectangle.
            invalid_count = (
                prefix[x2 + 1][y2 + 1]
                - prefix[x1][y2 + 1]
                - prefix[x2 + 1][y1]
                + prefix[x1][y1]
            )

            valid = invalid_count == 0

            if valid:
                largest = max(largest, area)

    return largest

if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input9.txt"

    red_tiles = read_red_tiles(file)
    green_tiles = connect_red_tiles(red_tiles)
    green_tiles = fill_green_tiles(red_tiles, green_tiles)

    print(
        "The largest grid has an area of:",
        red_tile_area_2(red_tiles, green_tiles)
    )