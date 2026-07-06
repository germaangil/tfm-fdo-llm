import pandas as pd

# Input data file path
input_file = "temp_minmax_input.csv"

# Output data file path
output_file = "temp_minmax_output.csv"

# Load the input data into a DataFrame
df_input = pd.read_csv(input_file)

# Create a new DataFrame with the same structure but with different column names
df_output = df_input.rename(columns={'date': 'date', 'temperature': 'temperature'})

# Write the output DataFrame to the specified output file
df_output.to_csv(output_file, index=False)