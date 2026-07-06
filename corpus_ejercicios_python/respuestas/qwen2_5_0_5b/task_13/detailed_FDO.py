import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_celsius_k_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'date': input_data['date'],
    'temperature_k': input_data['temperature'] * 1e3  # Convert from Celsius to Kelvin
})

# Write the output data to a CSV file
output_data.to_csv('temp_kelvin_output.csv', index=False)