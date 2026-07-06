import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('tips_qcut_input.csv')

# Transform the input data into the desired format
output_data = input_data[['total_bill', 'tip']].apply(lambda x: x.quantile(q=4), axis=1).reset_index(drop=True)

# Write the transformed data back to the CSV file
output_data.to_csv('tips_quartiles.csv', index=False)