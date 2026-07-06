import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_minmax_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'date': input_data['date'].values.reshape(-1, 2),
    'min': input_data['temperature'].min(),
    'max': input_data['temperature'].max()
})

# Save the output data to a new CSV file
output_data.to_csv('temp_minmax_output.csv', index=False)