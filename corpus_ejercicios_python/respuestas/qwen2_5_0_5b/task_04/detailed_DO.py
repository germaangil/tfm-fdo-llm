import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('temp_mensual_input.csv')

# Create a new DataFrame with the same structure but with the expected output
output_data = pd.DataFrame({
    'year': [int(year) for year in input_data['date']],
    'temperature': [float(temp) for temp in input_data['temperature']]
})

# Save the output to a CSV file
output_data.to_csv('temp_anual_real.csv', index=False)