import pandas as pd

# Read the input data from the current directory
input_data = pd.read_csv('temp_rolling_input.csv')

# Assuming the expected output is stored in a new CSV file named 'temp_rolling_output.csv'
output_file = 'temp_rolling_output.csv'

# Write the transformed data to the output file
output_df = input_data.copy()
output_df.to_csv(output_file, index=False)

print(f"Output saved to {output_file}")