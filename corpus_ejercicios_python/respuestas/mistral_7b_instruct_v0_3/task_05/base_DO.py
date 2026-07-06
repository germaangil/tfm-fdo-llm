import csv
from collections import defaultdict

# Read input files and store data in a dictionary
data = defaultdict(lambda: {'region': '', 'gdp_value': 0})

for filename in ['gdp_regiones_raw.csv', 'gdp_continentes_real.csv']:
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            country, region, gdp_value = row
            data[filename.replace('_raw', '').replace('_real', '')][region] = float(gdp_value)

# Write output file
output_data = {'region': '', 'gdp_value': 0}
for region, gdp_value in data['gdp_regiones_raw'].items():
    output_data['region'] = region
    output_data['gdp_value'] += gdp_value

with open('gdp_continentes_real.csv', 'w') as f:
    writer = csv.DictWriter(f, fieldnames=['region', 'gdp_value'])
    writer.writeheader()
    writer.writerow(output_data)