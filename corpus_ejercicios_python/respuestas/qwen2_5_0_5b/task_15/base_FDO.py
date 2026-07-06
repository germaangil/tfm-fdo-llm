import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_minmax_input.csv')

# Write the transformed DataFrame to the output CSV file
output_df = input_df.copy()
output_df['min'] = output_df.groupby('date')['temperature'].transform(min)
output_df['max'] = output_df.groupby('date')['temperature'].transform(max)

# Save the output DataFrame back to a new CSV file
output_df.to_csv('temp_minmax_output.csv', index=False)