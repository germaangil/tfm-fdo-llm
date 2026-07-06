import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('seattle_fill_input.csv')

# Forward fill the 'temp_max' column to replace NaNs with the last observed value
output_df = input_df.fillna(method='ffill')

# Write the transformed DataFrame to a new CSV file
output_df.to_csv('seattle_filled.csv', index=False)