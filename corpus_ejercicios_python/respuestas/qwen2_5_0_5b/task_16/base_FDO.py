import pandas as pd
import json

# Load the input CSV file
df = pd.read_csv('temp_to_json_input.csv')

# Convert DataFrame to JSON array of dictionaries
output_data = df.to_dict(orient='records')

# Write the output JSON to a new file
with open('temp_records.json', 'w') as f:
    json.dump(output_data, f, indent=4)

print("Output written successfully.")