import pandas as pd
import json

# Read the input CSV file
df = pd.read_csv('temp_to_json_input.csv')

# Convert the DataFrame to a JSON array of records
json_records = df.to_json(orient='records')

# Write the JSON array to the output file
with open('temp_records.json', 'w') as f:
    f.write(json_records)