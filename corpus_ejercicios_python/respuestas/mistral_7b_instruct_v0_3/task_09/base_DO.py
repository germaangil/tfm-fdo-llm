import csv
from collections import defaultdict

# Read the input files
gdp_names = defaultdict(str)
with open('world_gdp_names.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        gdp_names[row['code']] = row['country_name']

gdp_values = {}
with open('world_gdp_codes.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        gdp_values[row['code']] = row['gdp_value']

# Merge the data
merged_data = []
for code in gdp_values.keys():
    merged_data.append({'code': code, 'country_name': gdp_names[code], 'gdp_value': gdp_values[code]})

# Write the output file
with open('world_gdp_merged.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['code', 'country_name', 'gdp_value'])
    writer.writeheader()
    writer.writerows(merged_data)