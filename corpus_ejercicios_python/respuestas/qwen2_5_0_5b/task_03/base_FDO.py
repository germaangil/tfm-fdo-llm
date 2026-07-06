import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_diaria_real.csv')

# Create the output DataFrame with transformed data
output_df = input_df.copy()
output_df['date'] = pd.to_datetime(output_df['date'])
output_df.set_index('date', inplace=True)

# Transform the 'temperature' column to monthly averages
monthly_avg_temperatures = output_df.resample('M').mean()

# Write the output DataFrame to a new CSV file
output_df.to_csv('temp_mensual_real.csv', index=False)