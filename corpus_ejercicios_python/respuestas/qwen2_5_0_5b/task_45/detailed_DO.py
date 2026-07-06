import pandas as pd

# Input data
input_data = pd.read_csv('gapminder_input.csv')

# Expected output data
output_data = pd.read_csv('gapminder_logpop.csv')

# Rename columns in expected output to match input
output_data.columns = ['country', 'year', 'pop', 'log_pop']

# Merge the two DataFrames on country and year
merged_data = pd.merge(input_data, output_data[['country', 'year']], left_on='country', right_on='country')

# Drop duplicate rows to ensure uniqueness of countries and years
merged_data.drop_duplicates(inplace=True)

# Save the merged DataFrame to a new CSV file
merged_data.to_csv('gapminder_output.csv', index=False)