import csv
import json

def transform_data(input_file, output_file):
  with open(input_file, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    data = list(reader)

  with open(output_file, 'w') as jsonfile:
    json.dump(data, jsonfile, indent=4)

if __name__ == "__main__":
  input_file = "temp_to_json_input.csv"
  output_file = "temp_records.json"
  transform_data(input_file, output_file)