import pandas as pd

# Read the input CSV file
input_file = 'temp_celsius_raw.csv'
df_input = pd.read_csv(input_file)

# Write the transformed data to a new CSV file with different column names
output_file = 'temp_fahrenheit_real.csv'
df_output = df_input.rename(columns={'date': 'date', 'temperature': 'temperature_f'})

# Save the DataFrame to the new CSV file
df_output.to_csv(output_file, index=False)