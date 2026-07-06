import pandas as pd

# Read the input file
input_data = pd.read_csv('tips_pivot_input.csv', header=None)

# Pivot the data
pivot_data = input_data.pivot(index=False, columns='size', values='tip')

# Filter the data by meal type (Dinner and Lunch)
meal_types = ['Dinner', 'Lunch']
pivot_data = pivot_data[meal_types]

# Group the data by day and calculate the average tip for each meal type
grouped_data = pivot_data.groupby('day').mean()

# Fill NaN values for the 'Lunch' column on days where only 'Dinner' was present
grouped_data.fillna(method='ffill', inplace=True)

# Write the output file
output_data = grouped_data.reset_index()
output_data.to_csv('tips_pivot.csv', index=False, header=True)