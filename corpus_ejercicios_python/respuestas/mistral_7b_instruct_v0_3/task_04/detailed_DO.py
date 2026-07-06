import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_mensual_input.csv', parse_dates=['date'], index_col='date')

# Calculate the annual temperature for each year
input_df['year'] = input_df.index.year
annual_temperature = input_df.groupby('year')['temperature'].mean()

# Create a DataFrame with the calculated annual temperature
output_df = pd.DataFrame({'year': annual_temperature.index, 'temperature': annual_temperature.values})

# Write the output CSV file
output_df.to_csv('temp_anual_real.csv', index=False)