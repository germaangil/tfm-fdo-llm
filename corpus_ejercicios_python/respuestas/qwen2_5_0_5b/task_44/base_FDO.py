import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('titanic_vc_input.csv')

# Transform the data to match the expected output format
output_data = input_data.copy()
output_data['class'] = output_data['class'].astype(int)
output_data['count'] = output_data.groupby('class')['class'].transform('size')
output_data.rename(columns={'class': 'class', 'count': 'count'}, inplace=True)

# Write the transformed data to the CSV file
output_data.to_csv('titanic_class_counts.csv', index=False)