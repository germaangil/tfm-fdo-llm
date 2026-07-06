import pandas as pd

# Read input data
input_data = pd.read_csv('seattle_center_input.csv')

# Calculate the mean temperature for each month
month_means = input_data.groupby(input_data['date'].dt.month)['temp_max'].mean()

# Center the temperature values by subtracting the mean for each month
input_data['temp_centered'] = input_data['temp_max'] - month_means

# Write output data
output_data = input_data[['date', 'temp_max', 'temp_centered']]
output_data.to_csv('seattle_centered.csv', index=False)