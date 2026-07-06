import csv
import math
from pathlib import Path

# Read the input file
input_file = Path('stocks_input.csv')
data = []
with input_file.open('r') as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header line
    shape = (len(list(reader)), len(header) - 1)  # Exclude the 'price' column for calculations
    data = list(reader)

# Calculate the percentage change for each row
for row in data:
    row[-1] = round(math.nan_to_num((row[-1] - data[0][-1]) / data[0][-1]) * 100, 4)

# Write the output file
output_file = Path('stocks_pct.csv')
with output_file.open('w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header + ['pct_change'])
    writer.writerows(data)