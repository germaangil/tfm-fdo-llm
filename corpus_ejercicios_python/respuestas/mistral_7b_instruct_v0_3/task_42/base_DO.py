import csv
import os

def fill_missing_values(data):
    for i, row in enumerate(data):
        if not row[1]:
            data[i] = (row[0], 15.0)  # Replace missing values with a fill value (15.0 in this case)
    return data

def process_files():
    input_files = [f for f in os.listdir('.') if f.endswith('.csv')]
    output_files = [f.replace('.csv', '_filled.csv') for f in input_files]

    for input_file, output_file in zip(input_files, output_files):
        with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
            reader = csv.reader(infile)
            data = list(reader)
            data = fill_missing_values(data)
            writer = csv.writer(outfile)
            writer.writerows(data)

process_files()