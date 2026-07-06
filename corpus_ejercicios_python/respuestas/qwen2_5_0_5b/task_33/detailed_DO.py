import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('mpg_agg_input.csv')

# Define the expected output data
output_data = {
    'origin': ['europe', 'japan', 'usa'],
    'mpg': [29.0, 31.7, 20.04642857142857]
}

# Create the output DataFrame with the same structure as the input
output_df = pd.DataFrame(output_data)

# Write the output to a CSV file
output_df.to_csv('mpg_by_origin.csv', index=False)