import pandas as pd

# Read the input CSV file
input_file = 'co2_input.csv'
df_input = pd.read_csv(input_file)

# Define the output file name
output_file = 'co2_annual.csv'

# Create a DataFrame from the input data
df_output = df_input.copy()

# Resample the data to annual means
df_output['year'] = pd.to_datetime(df_output['date']).dt.year
df_output['co2'] = df_output['co2'].resample('A').mean()

# Save the output DataFrame to the new CSV file
df_output.to_csv(output_file, index=False)