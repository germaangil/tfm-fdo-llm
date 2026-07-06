import pandas as pd

# Load the input data
input_data = pd.read_csv('airpassengers_input.csv')

# Rename columns to match expected output
input_data.columns = ['year', 'April', 'August', 'December', 'February', 'January', 'July', 'June', 'March', 'May', 'November', 'October', 'September']

# Save the output data
output_data = input_data.copy()
output_data.to_csv('airpassengers_wide.csv', index=False)

print("Output saved successfully.")