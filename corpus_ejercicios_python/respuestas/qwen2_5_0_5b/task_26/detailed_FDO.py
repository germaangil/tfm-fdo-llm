import pandas as pd

# Load the input data
input_data = pd.read_csv('linnerud_input.csv')

# Define the function to calculate 'situps_per_pulse'
def calculate_situps_per_pulse(df):
    df['situps_per_pulse'] = df['Situps'] / df['Pulse']
    return df

# Apply the function to the input DataFrame
output_data = calculate_situps_per_pulse(input_data)

# Save the output data to a new CSV file
output_data.to_csv('linnerud_ratio.csv', index=False)