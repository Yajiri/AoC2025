from pathlib import Path

def trash_compactor_col(file):
    numbers = []
    operators = []
    lines = []
    finalResult = 0

    with open(file, "r") as f:
        for line in f:
            lines.append(line.strip())

    operators = list(lines[-1].split())

    for line in lines[:-1]:
        numbers.append([int(num) for num in line.split()])

    for col in range(len(operators)):
        if operators[col] == '*':
            result = 1
            values = []
            number_string = [str(row[col]) for row in numbers]
            width = max(len(s) for s in number_string)

            for digit_col in range(width):
                value = ""

                for s in number_string:
                    if digit_col < len(s):
                        value += s[digit_col]

                if value:
                    values.append(int(value))        

            for v in values:
                result *= v

        if operators[col] == '+':
            result = 0
            number_string = [str(row[col]) for row in numbers]
            values = []
            width = max(len(s) for s in number_string)

            for digit_col in range(width):
                value = ""

                for s in number_string:
                    if digit_col < len(s):
                        value += s[digit_col]

                if value:
                    values.append(int(value))        
                    
                for v in values:
                    result += v

        finalResult += result
    
    return finalResult

if __name__ == "__main__":
    file = file = Path(__file__).parent / ".." / "inputs" / "input6.txt"
    print("The total sum of all math problems is:", trash_compactor_col(file))