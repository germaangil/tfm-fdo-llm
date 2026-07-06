import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('diabetes_input.csv')

# Define the expected output data
output_data = pd.read_csv('diabetes_norm.csv')

# Concatenate the two DataFrames to produce the desired output
output_df = pd.concat([input_data, output_data], axis=0)

# Save the concatenated DataFrame to a new CSV file
output_df.to_csv('diabetes_output.csv', index=False)