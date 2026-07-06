import pandas as pd

# Read the input CSV file
input_file = 'iowa_input.csv'
df_input = pd.read_csv(input_file)

# Transform the data to create the desired output CSV file
output_file = 'iowa_cumulative.csv'
df_output = df_input.copy()
df_output['cumulative'] = df_output['net_generation'].cumsum()

# Write the transformed DataFrame back to the output CSV file
df_output.to_csv(output_file, index=False)