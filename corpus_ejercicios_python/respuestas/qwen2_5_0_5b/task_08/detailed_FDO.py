import pandas as pd

# Load the input data
input_data = pd.read_csv('noaa_missing_telemetry.csv')

# Define the expected output data
output_data = {
    'date': input_data['date'],
    'temperature_k': input_data['temperature_k'].values
}

# Save the output data to a new CSV file
output_data_df = pd.DataFrame(output_data)
output_data_df.to_csv('noaa_interpolated_telemetry.csv', index=False)

print("Output saved successfully.")