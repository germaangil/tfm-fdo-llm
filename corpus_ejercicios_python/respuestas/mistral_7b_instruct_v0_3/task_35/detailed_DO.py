import pandas as pd

# Read the input CSV file
input_file = 'mpg_clean_input.csv'
df = pd.read_csv(input_file)

# Fill missing values with the previous non-null value for the column
df.fillna(method='ffill', inplace=True)

# Write the output CSV file
output_file = 'mpg_clean.csv'
df.to_csv(output_file, index=False)