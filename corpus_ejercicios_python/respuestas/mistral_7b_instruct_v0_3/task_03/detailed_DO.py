import pandas as pd

# Read the input data file
input_data = pd.read_csv('temp_diaria_real.csv', parse_dates=['date'], index_col='date')

# Calculate the monthly mean temperature
monthly_means = input_data['temperature'].resample('M').mean()

# Rename the index to match the expected output format
monthly_means.index = monthly_means.index.strftime('%Y-%m')

# Calculate the average temperature for each month
monthly_means = monthly_means.reset_index().groupby('index')['temperature'].mean()

# Write the output data to the expected output file
monthly_means.to_csv('temp_mensual_real.csv', index_label='date')