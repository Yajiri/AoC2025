from pathlib import Path

def invalid_ids_partitioned(file):
    with open(file, "r") as f:
        line = f.read().strip()

    ranges = [
        tuple(map(int, token.split("-")))
        for token in line.split(",")
    ]

    invalidNumberValue = 0

    for start, end in ranges:
        for n in range(start, end +1):
            s = str(n)
            for parts in range(2, len(s) + 1):
                if len(s) % parts != 0:
                    continue
                chunk_size = len(s) // parts
                pattern = s[:chunk_size]

                if pattern * parts == s:
                    invalidNumberValue += n
                    break

    return invalidNumberValue

if __name__ == "__main__":
    file = Path(__file__).parent / ".." / "inputs" / "input2.txt"
    print("The total sum of all are:", invalid_ids_partitioned(file))