import pandas as pd

# Read the input CSV file
input_file = 'airpassengers_input.csv'
df_input = pd.read_csv(input_file)

# Write the transformed data to an output CSV file
output_file = 'airpassengers_wide.csv'
df_output = df_input.pivot(index='year', columns='month', values='passengers')

# Save the output DataFrame to the specified output file
df_output.to_csv(output_file, index=False)