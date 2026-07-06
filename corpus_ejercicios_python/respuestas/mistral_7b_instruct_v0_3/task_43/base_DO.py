import csv
from typing import List

def read_csv(file_name: str) -> List[List[str]]:
    with open(file_name, 'r') as file:
        reader = csv.reader(file)
        header = next(reader)
        data = list(reader)
    return data

def write_csv(data: List[List[str]], output_file: str):
    with open(output_file, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)

def main():
    input_file = "iowa_input.csv"
    output_file = "iowa_cumulative.csv"

    data = read_csv(input_file)

    # Add a new column 'cumulative'
    data[0].append('cumulative')

    # Calculate cumulative sum
    for row in data[1:]:
        row.append(sum(int(cell) for cell in row[:-1]))

    write_csv(data, output_file)

if __name__ == "__main__":
    main()