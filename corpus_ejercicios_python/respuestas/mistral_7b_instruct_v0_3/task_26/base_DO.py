import csv

def calculate_ratio(situps, pulse):
    return situps / pulse if pulse != 0 else None

input_file = "linnerud_input.csv"
output_file = "linnerud_ratio.csv"

with open(input_file, mode='r') as input_csv, open(output_file, mode='w', newline='') as output_csv:
    reader = csv.reader(input_csv)
    writer = csv.writer(output_csv)

    # Read the header line
    header = next(reader)

    # Calculate the new column value for each row
    for row in reader:
        row.append(calculate_ratio(row[1], row[6]))  # Assuming the columns are indexed as shown in the input data
        header.append('situps_per_pulse')

    # Write the modified header and rows to the output CSV file
    writer.writerow(header)
    writer.writerows(reader)