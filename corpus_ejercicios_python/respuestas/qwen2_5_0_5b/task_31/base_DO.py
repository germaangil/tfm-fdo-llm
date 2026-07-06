import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('tips_ratio_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['total_bill', 'tip', 'sex', 'smoker', 'day', 'time', 'size', 'tip_pct']].to_csv('tips_pct.csv', index=False)

print(output_data)