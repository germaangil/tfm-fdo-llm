import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('seattle_center_input.csv', parse_dates=['date'], index_col='date')

# Calculate the centered temperature by subtracting the mean of the temperatures
mean_temp = input_df['temp_max'].mean()
centered_temp = input_df['temp_max'] - mean_temp

# Create a new DataFrame with the original columns and the centered temperature
output_df = input_df.copy()
output_df['temp_centered'] = centered_temp

# Write the output CSV file
output_df.to_csv('seattle_centered.csv', index_label='date')