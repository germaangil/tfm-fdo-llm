import csv
import os
import sys

# Read input file
input_file = 'temp_minmax_input.csv'
with open(input_file, 'r') as infile:
    reader = csv.reader(infile)
    data = list(reader)

# Extract the shape and columns from the input data
shape = (len(data), 2)
columns = data[0]
data = data[1:]

# Process the data to group by month and compute min and max
import calendar
months = [calendar.month_name[data[i][0].index('-') + 1] for i in range(1, len(data))]
grouped = [[] for _ in range(12)]
for i, row in enumerate(data):
    grouped[calendar.monthrange(int(row[0].split('-')[0]), int(row[0].split('-')[1]))[1] - 1].append(row)

min_max = [(min([row[1] for row in group]), max([row[1] for row in group])) for group in grouped]

# Create the output data with the new columns
output_data = [columns + ['min', 'max']]
for i, (min_val, max_val) in enumerate(min_max):
    month = months[i]
    output_data.append([f'{month}-1', min_val, max_val])
    output_data.append([f'{month}-2', min_val, max_val])
    output_data.append([f'{month}-3', min_val, max_val])
    output_data.append([f'{month}-4', min_val, max_val])
    output_data.append([f'{month}-5', min_val, max_val])
    output_data.append([f'{month}-6', min_val, max_val])
    output_data.append([f'{month}-7', min_val, max_val])
    output_data.append([f'{month}-8', min_val, max_val])
    output_data.append([f'{month}-9', min_val, max_val])
    output_data.append([f'{month}-10', min_val, max_val])
    output_data.append([f'{month}-11', min_val, max_val])
    output_data.append([f'{month}-12', min_val, max_val])

# Write output file
output_file = 'temp_minmax_output.csv'
with open(output_file, 'w', newline='') as outfile:
    writer = csv.writer(outfile)
    writer.writerows(output_data)

# Generate FAIR metadata for both input and output files
input_metadata = {
    'conformsTo': 'RO-Crate 1.1 (FAIR Digital Object / Research Object