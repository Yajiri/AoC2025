from pathlib import Path

def trash_compactor_col(file):

    lines = []

    with open(file, "r") as f:
        for line in f:
            lines.append(line.rstrip("\n"))

    row1 = lines[0]
    row2 = lines[1]
    row3 = lines[2]
    row4 = lines[3]
    operators = lines[4]

    operator_positions = []

    for i, ch in enumerate(operators):
        if ch in "+*":
            operator_positions.append(i)

    finalResult = 0

    for i in range(len(operator_positions)):

        start = operator_positions[i]

        if i < len(operator_positions) - 1:
            end = operator_positions[i + 1]
        else:
            end = len(operators)

        grid_rows = [
            row1[start:end].rstrip(),
            row2[start:end].rstrip(),
            row3[start:end].rstrip(),
            row4[start:end].rstrip()
        ]

        width = max(len(r) for r in grid_rows)

        grid = []

        for r in grid_rows:

            row_grid = list(r)

            while len(row_grid) < width:
                row_grid.append(" ")

            grid.append(row_grid)

        values = []

        for grid_col in range(width):

            value = ""

            for grid_row in range(4):

                char = grid[grid_row][grid_col]

                if char != " ":
                    value += char

            if value:
                values.append(int(value))

        operator = operators[start]

        if operator == "+":
            result = sum(values)

        elif operator == "*":
            result = 1

            for v in values:
                result *= v

        finalResult += result

        if i in [0, 998, 999]:
            print()
            print("COLUMN", i)
            print("OPERATOR", operator)
            print("ROWS")
            for r in grid_rows:
                print(repr(r))
            print("VALUES", values)
            print("RESULT", result)

    return finalResult


if __name__ == "__main__":

    file = Path(__file__).parent / ".." / "inputs" / "input6.txt"

    print(
        "The total sum of all math problems is:",
        trash_compactor_col(file)
    )