import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_to_json_input.csv', header=None, skiprows=1)

# Rename the columns for consistency
input_df.columns = ['date', 'temperature']

# Convert the DataFrame to a list of dictionaries
output_list = input_df.to_dict('records')

# Write the output JSON file
output_df.to_json('temp_records.json', orient='records', lines_close_brackets=True)