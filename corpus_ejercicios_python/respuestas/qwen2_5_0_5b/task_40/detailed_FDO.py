import pandas as pd

# Load the input data
input_data = pd.read_csv('sunspots_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'YEAR': input_data['YEAR'].values[:-1],
    'SUNACTIVITY': input_data['SUNACTIVITY'].values[:-1],
    'diff': input_data['SUNACTIVITY'].values[1:]
})

# Save the output data to a new CSV file
output_data.to_csv('sunspots_diff.csv', index=False)

print("Output saved successfully.")