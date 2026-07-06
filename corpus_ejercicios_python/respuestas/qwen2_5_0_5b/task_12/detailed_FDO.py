import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_dates_input.csv')

# Create the output data with new columns
output_data = pd.DataFrame({
    'date': input_data['date'],
    'temperature': input_data['temperature'],
    'year': input_data['year'],
    'month': input_data['month'],
    'day': input_data['day']
})

# Save the output data to a CSV file
output_data.to_csv('temp_dates_features.csv', index=False)