import pandas as pd

# Read input data
input_data = pd.read_csv('temp_dates_input.csv')

# Extract year, month, day from 'date' column
input_data['year'] = input_data['date'].apply(lambda x: x.year)
input_data['month'] = input_data['date'].apply(lambda x: x.month)
input_data['day'] = input_data['date'].apply(lambda x: x.day)

# Write output data
output_data = input_data.copy()
output_data.to_csv('temp_dates_features.csv', index=False)