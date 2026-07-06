import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_rolling_input.csv')

# Create the output data
output_data = pd.DataFrame({
    'date': input_data['date'],
    'temperature': input_data['temperature'],
    'rolling_mean_7': input_data['temperature'].rolling(window=7).mean()
})

# Save the output data to a new CSV file
output_data.to_csv('temp_rolling_output.csv', index=False)