import pandas as pd

# Read the input CSV file
input_data = pd.read_csv('co2_input.csv', header=None, skiprows=1)
input_data.columns = ['date', 'co2']
input_data['date'] = pd.to_datetime(input_data['date'])

# Group data by year and calculate the average CO2 level
output_data = input_data.groupby(input_data['date'].dt.year).mean()

# Rename the columns and save the output data to a new CSV file
output_data.rename(columns={'co2': 'co2'}, inplace=True)
output_data.to_csv('co2_annual.csv', index=False)