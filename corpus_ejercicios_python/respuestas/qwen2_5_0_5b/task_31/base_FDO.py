import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('tips_ratio_input.csv')

# Create the output DataFrame with the desired transformation
output_data = input_data.copy()
output_data['tip_pct'] = output_data[['total_bill', 'tip']].div(output_data[['total_bill', 'tip']].sum(axis=1))

# Save the transformed data back to the CSV file
output_data.to_csv('tips_pct.csv', index=False)