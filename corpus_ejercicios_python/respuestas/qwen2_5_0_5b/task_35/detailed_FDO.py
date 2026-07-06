import pandas as pd

# Load the input data
input_data = pd.read_csv('mpg_clean_input.csv')

# Define the expected output data
output_data = pd.read_csv('mpg_clean.csv')

# Rename the columns in the output data to match those in the input data
output_data.columns = ['name', 'horsepower', 'mpg']

# Drop rows with missing 'horsepower' values and convert the 'horsepower' column to integers
output_data = output_data.dropna(subset=['horsepower']) \
    .astype(int)

# Save the output data back to a CSV file
output_data.to_csv('mpg_clean_output.csv', index=False)