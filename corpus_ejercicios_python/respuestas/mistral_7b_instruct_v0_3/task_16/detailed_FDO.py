import pandas as pd

# Read the input CSV file
df = pd.read_csv('temp_to_json_input.csv')

# Write the output JSON file with 'records' orientation
df.to_json('temp_records.json', orient='records')