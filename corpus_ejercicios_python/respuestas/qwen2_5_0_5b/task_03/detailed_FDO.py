import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_diaria_real.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'date': [pd.to_datetime(date).strftime('%Y-%m') for date in input_data['date']],
    'temperature': [float(temp) for temp in input_data['temperature']]
})

# Save the output data to a new CSV file
output_data.to_csv('temp_mensual_real.csv', index=False)

print("Output saved successfully.")