import csv
import os

# Read input files
input_files = ['world_gdp_input.csv']
total_gdp = {'scope': '', 'gdp_usd': 0}

for file in input_files:
    if os.path.isfile(file):
        with open(file, 'r') as f:
            reader = csv.reader(f)
            header = next(reader)
            for row in reader:
                total_gdp['gdp_usd'] += float(row[1])
                total_gdp['scope'] = row[2]

# Write output file
output_file = 'world_gdp_total.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(('scope', 'gdp_usd'))
    writer.writerow([total_gdp['scope'], total_gdp['gdp_usd']])