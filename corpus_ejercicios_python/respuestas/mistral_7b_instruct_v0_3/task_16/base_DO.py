import csv
import json

# Read the CSV file
input_file = 'temp_to_json_input.csv'
data = []
with open(input_file, 'r') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    for row in csv_reader:
        data.append(row)

# Write the JSON file
output_file = 'temp_records.json'
with open(output_file, 'w') as jsonfile:
    json.dump(data, jsonfile, indent=4)