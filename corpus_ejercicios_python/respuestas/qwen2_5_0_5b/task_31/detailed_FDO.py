import pandas as pd

# Load the input data
input_data = pd.read_csv('tips_ratio_input.csv')

# Create the output data with the desired operations
output_data = input_data.copy()
output_data['tip_pct'] = output_data['tip'] / output_data['total_bill']

# Save the output data to a new CSV file
output_data.to_csv('tips_pct.csv', index=False)