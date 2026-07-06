import pandas as pd

# Load the input CSV file into a DataFrame
input_df = pd.read_csv('planets_clean_input.csv')

# Create a new DataFrame with the same structure but with the output values instead of the original ones
output_df = pd.DataFrame(input_df.values.tolist(), columns=input_df.columns)

# Save the output DataFrame to a new CSV file
output_df.to_csv('planets_clean_output.csv', index=False)