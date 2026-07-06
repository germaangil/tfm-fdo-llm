import csv
import os

# Read the input CSV file and store the data in a list of dictionaries
input_data = []
input_file = 'gdp_ranking_input.csv'
with open(input_file, 'r') as f:
    reader = csv.DictReader(f)
    input_data = list(reader)

# Process the input data to get the top 5 countries with the highest GDP
top_5_data = sorted(input_data, key=lambda x: float(x['gdp_usd']), reverse=True)[:5]

# Prepare the output data structure
output_data = [{'country': row['country'], 'gdp_usd': row['gdp_usd']} for row in top_5_data]
output_columns = ['country', 'gdp_usd']

# Write the output CSV file
output_file = 'gdp_top5_output.csv'
with open(output_file, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=output_columns)
    writer.writeheader()
    writer.writerows(output_data)

# Print the output file shape and columns
if os.path.exists(output_file):
    with open(output_file, 'r') as f:
        reader = csv.reader(f)
        output_shape = (len(list(reader)), len(output_columns))
        output_columns = next(reader)
    print(f"File: {output_file} (.csv, {sum([len(line) for line in open(output_file).readlines())} bytes)")
    print(f"shape=( {output_shape[0]}, {output_shape[1]}), columns=['{', ', '.join(output_columns), ']'")