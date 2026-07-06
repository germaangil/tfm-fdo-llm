import pandas as pd

# Input data
input_data = pd.read_csv('temp_rolling_input.csv')

# Output data
output_data = pd.read_csv('temp_rolling_output.csv')

# Rename columns to match expected output
output_data.columns = ['date', 'temperature', 'rolling_mean_7']

# Merge the two DataFrames on date while keeping the original order of rows
merged_data = pd.merge(input_data, output_data, left_on='date', right_on='date', how='left')

# Drop duplicate rows if any
merged_data.drop_duplicates(inplace=True)

# Save the merged DataFrame to a new CSV file
merged_data.to_csv('temp_rolling_output_merged.csv', index=False)