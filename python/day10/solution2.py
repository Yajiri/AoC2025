from pathlib import Path
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import re

#test that both test runs on merge
def matches(a, b):
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x != y:
            return False
    return True


def solve_and_return_best(target, buttons):
    num_buttons = len(buttons)
    num_counters = len(target)

    matrix = np.zeros((num_counters, num_buttons))

    for button_index, button in enumerate(buttons):
        for counter in button:
            matrix[counter][button_index] = 1

    objective = np.ones(num_buttons)

    constraints = LinearConstraint(matrix, target, target)

    bounds = Bounds(np.zeros(num_buttons), np.full(num_buttons, np.inf))

    result = milp(
        c=objective,
        integrality=np.ones(num_buttons),
        bounds=bounds,
        constraints=constraints,
    )

    if not result.success:
        raise ValueError(f"No solution found: {result.message}")

    return int(round(result.fun))


def main2(file):

    targets = []
    all_buttons = []

    with open(file, "r") as f:
        for line in f:
            line = line.strip()

            target_match = re.search(r"\{([\d,]+)\}", line)

            if not target_match:
                continue

            target = [int(x) for x in target_match.group(1).split(",")]

            targets.append(target)

            buttons = []

            for button_text in re.findall(r"\((.*?)\)", line):
                button = [int(x) for x in button_text.split(",")]
                buttons.append(button)
            all_buttons.append(buttons)

        total_value = 0

    for i in range(len(targets)):
        best = solve_and_return_best(targets[i], all_buttons[i])
        # print("Machine", i + 1, "requires", best, "presses")
        total_value += best

    return total_value


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input10.txt"
    main2(file)
    print(f"Total value (sum of all best presses) = {main2(file)}")
