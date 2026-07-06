import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('temp_dates_input.csv')

# Create a new DataFrame with the same structure but with the expected output
output_data = pd.DataFrame({
    'date': input_data['date'],
    'temperature': input_data['temperature'],
    'year': input_data['year'],
    'month': input_data['month'],
    'day': input_data['day']
})

# Save the output to a CSV file
output_data.to_csv('temp_dates_features.csv', index=False)