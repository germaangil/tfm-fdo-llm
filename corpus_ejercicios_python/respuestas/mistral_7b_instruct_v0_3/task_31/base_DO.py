import csv
import numpy as np
from math import fsum

# Read the input file(s) in the current directory
files = [f for f in open('input_files.txt', 'r').read().splitlines() if f]

# Initialize the output data
output_data = []

# Loop through each input file
for file in files:
    with open(file, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        shape = header + (8,)  # Add 'tip_pct' column
        data = [next(reader) + (0,) for _ in range(19)]  # Initialize 'tip_pct' column with zeros

        # Loop through each row of data
        for row in data:
            total_bill, tip = float(row[1]), float(row[2])
            sex, smoker, day, time, size = row[3], row[4], row[5], row[6], int(row[7])
            data[data.index(row)] = (row[0], tip, sex, smoker, day, time, size, tip / total_bill)

    output_data.append((header, data))

# Write the output file
with open('tips_pct.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    for header, data in output_data:
        writer.writerow(header)
        writer.writerows(data)