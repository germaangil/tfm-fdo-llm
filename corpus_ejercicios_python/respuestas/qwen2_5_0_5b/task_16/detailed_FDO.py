import pandas as pd
import json

# Read the input file
input_df = pd.read_csv('temp_to_json_input.csv')

# Convert to JSON
output_df = input_df.to_dict(orient='records')

# Write the output to a new file
with open('temp_records.json', 'w') as f:
    json.dump(output_df, f, indent=4)

print("Output written successfully.")