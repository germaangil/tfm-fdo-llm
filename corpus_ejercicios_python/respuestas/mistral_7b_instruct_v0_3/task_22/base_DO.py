import csv
from collections import defaultdict

# Read the input CSV file
input_file = 'airpassengers_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip the header line
    for row in reader:
        data.append(row)

# Prepare the output data structure
output_data = []
months = ['April', 'August', 'December', 'February', 'January', 'July', 'June', 'March', 'May', 'November', 'October', 'September']
for year, rows in groupby(data, key=lambda x: x[0]):
    year_data = [int(rows[0][2])] * 12  # Initialize all months with the first month's value for each year
    for row in rows:
        index = months.index(row[1])
        year_data[index] = int(row[2])
    output_data.append([year] + year_data)

# Write the output CSV file
output_file = 'airpassengers_wide.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_data)