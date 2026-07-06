import pandas as pd

# Read the input CSV file
input_file = 'tips_agg_input.csv'
df_input = pd.read_csv(input_file)

# Write the transformed data to the output CSV file
output_file = 'tips_by_day.csv'
df_output = df_input.groupby('day')['tip'].mean().reset_index()

# Save the DataFrame to the output CSV file
df_output.to_csv(output_file, index=False)