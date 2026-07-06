import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_celsius_raw.csv')

# Transform the data
output_df = input_df.copy()
output_df['temperature_f'] = output_df['temperature'].apply(lambda x: round((x * 9/5) + 32))

# Write the transformed DataFrame back to a new CSV file
output_df.to_csv('temp_fahrenheit_real.csv', index=False)