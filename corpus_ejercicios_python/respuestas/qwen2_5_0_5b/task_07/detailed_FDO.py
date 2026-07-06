import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_celsius_raw.csv')

# Create the expected output data
output_data = {
    'date': input_data['date'],
    'temperature_f': input_data['temperature'].apply(lambda x: round(x * 9/5 + 32))
}

# Write the output data to a CSV file
output_data_df = pd.DataFrame(output_data)
output_data_df.to_csv('temp_fahrenheit_real.csv', index=False)

print("Output file written successfully.")