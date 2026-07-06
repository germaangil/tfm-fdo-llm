import pandas as pd

# Input data file path
input_file = 'temp_to_json_input.csv'

# Output data file path
output_file = 'temp_records.json'

# Read the input CSV file into a DataFrame
df = pd.read_csv(input_file)

# Convert the DataFrame to JSON
json_data = df.to_json(orient='records')

# Write the JSON data to the output file
with open(output_file, 'w') as f:
    f.write(json_data)