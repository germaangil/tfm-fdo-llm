import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('linnerud_input.csv')

# Calculate the 'situps_per_pulse' column
input_df['situps_per_pulse'] = input_df['Situps'] / input_df['Pulse']

# Write the output CSV file
output_df = input_df[['Chins', 'Situps', 'Jumps', 'Weight', 'Waist', 'Pulse', 'situps_per_pulse']]
output_df.to_csv('linnerud_ratio.csv', index=False)