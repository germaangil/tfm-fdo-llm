import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_celsius_raw.csv')

# Function to convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Apply the function to the 'temperature' column of the input dataframe
input_df['temperature_f'] = input_df['temperature'].apply(celsius_to_fahrenheit)

# Set the output file name and write the dataframe to the output CSV file
output_df = input_df[['date', 'temperature_f']]
output_df.to_csv('temp_fahrenheit_real.csv', index=False)

# Print the shape and columns of the output dataframe for verification
print(output_df.shape)
print(output_df.columns)