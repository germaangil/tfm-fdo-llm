import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('linnerud_input.csv')

# Write the transformed data to a new CSV file
output_df = input_df.copy()
output_df['situps_per_pulse'] = output_df['situps'] / output_df['pulse']

# Save the output DataFrame to a new CSV file
output_df.to_csv('linnerud_ratio.csv', index=False)