from pathlib import Path

def fresh_span(file):
    ranges = []

    reading_ranges = True

    with open(file, "r") as f:
        for line in f:
            line = line.strip()

            if not line: 
                break

            start, end = map(int, line.split("-"))
            ranges.append((start, end))
            ranges.sort()

            merged = []

            for start, end in ranges:
                if not merged:
                    merged.append((start, end))
                    continue

                last_start, last_end = merged[-1]

                if start <= last_end + 1:
                    merged[-1] = (last_start, max(last_end, end))
                else:
                    merged.append((start,end))

            fresh_items = 0

            for start, end in merged:
                fresh_items += end - start + 1

        return fresh_items
    
if __name__ == "__main__":
    file = file = Path(__file__).parent / ".." / "inputs" / "input5.txt"
    print("The total amount of fresh items are:", fresh_span(file))