import pandas as pd

# Load the input data
input_data = pd.read_csv('tips_qcut_input.csv')

# Define the function to bin the 'total_bill' column into four equal-sized bins
def bin_total_bill(data):
    return data.groupby(['total_bill']).apply(lambda x: x.quantile(0.25)).reset_index(name='Q1')
bin_result = bin_total_bill(input_data)

# Save the result to a new CSV file
output_data = pd.DataFrame(bin_result)
output_data.to_csv('tips_quartiles.csv', index=False)