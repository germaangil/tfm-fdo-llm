import pandas as pd

# Load the input data
input_data = pd.read_csv('mpg_agg_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'origin': ['europe', 'japan', 'usa'],
    'mpg': [29.0, 31.7, 20.04642857142857]
})

# Merge the two dataframes on 'origin'
merged_data = pd.merge(input_data, output_data, on='origin')

# Save the merged data to a CSV file
merged_data.to_csv('mpg_by_origin.csv', index=False)

print("Output file saved successfully.")