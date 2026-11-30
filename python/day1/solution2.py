#had to make it into a function in order to run the unittest_solution.py
from pathlib import Path


def count_passes(file_path):
    startpoint = 50
    hits = 0

    with open(file_path, "r") as file:
        for line in file:
            command = line.strip().upper()

            if not command:
                continue

            direction = command[0]
            move_steps = int(command[1:])

            #if move_steps >= 100:
                #full_laps = move_steps // 100
                #x += full_laps
                #move_steps = move_steps % 100

            if direction == "L":
                if startpoint == 0:
                    steps_to_zero = 100
                else:
                    steps_to_zero = 100 - startpoint

                if move_steps >= steps_to_zero:
                    remaining = move_steps - steps_to_zero
                    hits += 1 + remaining // 100
                startpoint = (startpoint + move_steps) % 100
                
            elif direction == "R":
                if startpoint == 0:
                    steps_to_zero = 100
                else:
                    steps_to_zero = startpoint
                if move_steps >= steps_to_zero:
                    remaining = move_steps - steps_to_zero
                    hits += 1 + remaining // 100

                startpoint = (startpoint - move_steps) % 100

    return hits


if __name__ == "__main__":
    file = Path(__file__).parent / ".." / "inputs" / "input1.txt"
    print("Stopped at 0", count_passes(file), "times")