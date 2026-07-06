import pandas as pd

# Read the input CSV file
input_file = 'temp_to_json_input.csv'
df = pd.read_csv(input_file)

# Write the DataFrame to JSON format
output_file = 'temp_records.json'
with open(output_file, 'w') as json_file:
    json_file.write(df.to_json(orient='records'))