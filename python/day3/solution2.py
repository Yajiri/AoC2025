from pathlib import Path


def largest_12_numbers(file):
    total = 0
    with open(file, "r") as f:
            for line in f:
                stringOfCode = line.strip()

                if not stringOfCode:
                    continue
        
                largest = 0
                y = 0
                start_index = 0

                largest_number = ""
                i = 0
                z = 12

                while z > 0:
                    largest = 0
                    start_index = i

                    while i < len(stringOfCode) - (z -1):
                        #This is here to ensure that we break on the first 9
                        if stringOfCode[i] == '9':
                            largest = 9
                            start_index = i + 1
                            break

                        #If there is no 9 we'd still need to find the largest number    
                        if int(stringOfCode[i]) > largest:
                            largest = int(stringOfCode[i])
                            start_index = i + 1
                        i += 1

                    #second loop, starting from the position just after the largest number we found.
                    largest_number += str(largest)
                    i = start_index
                    z -= 1

                total += int(largest_number)
    
            return total

if __name__ == "__main__":
    file = file = Path(__file__).parent / ".." / "inputs" / "input3.txt"
    print("The total sum is:", largest_12_numbers(file))