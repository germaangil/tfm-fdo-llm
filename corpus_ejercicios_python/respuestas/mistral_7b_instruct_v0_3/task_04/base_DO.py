import csv
from collections import defaultdict

# Read input file
input_file = 'temp_mensual_input.csv'
data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    for row in reader:
        data.append(row)

# Process data and calculate annual averages
year_data = defaultdict(list)
for row in data:
    year, temperature = row
    year_data[year].append(float(temperature))

annual_data = []
for year, temperatures in year_data.items():
    average = sum(temperatures) / len(temperatures)
    annual_data.append([year, average])

# Write output file
output_file = 'temp_anual_real.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(annual_data)

# Print the shapes and columns of the input and output data
print(f"Input data shape: {len(data), 2}")
print(f"Input data columns: ['year', 'temperature']")
print(f"Output data shape: {len(annual_data), 2}")
print(f"Output data columns: ['year', 'temperature']")