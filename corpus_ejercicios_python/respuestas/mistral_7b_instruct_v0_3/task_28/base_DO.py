import csv
import os

# Read the input file
input_file = 'planets_filter_input.csv'
output_file = 'planets_transit.csv'

input_data = []
with open(input_file, 'r') as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)  # Read the header
    for row in reader:
        input_data.append(row)

# Filter the data based on the 'method' column being 'Transit'
output_data = [row for row in input_data if row[1] == 'Transit']

# Write the output data to a new file
output_data_header = input_data[0]
output_data_body = output_data[1:]

with open(output_file, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(output_data_header)
    writer.writerows(output_data_body)

print(f"Wrote output to {output_file}")