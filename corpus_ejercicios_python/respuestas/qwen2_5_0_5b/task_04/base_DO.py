import pandas as pd

# Read the input data from the first CSV file
input_data = pd.read_csv('temp_mensual_input.csv')

# Write the transformed data to the output CSV file
output_data = input_data[['year', 'temperature']].rename(columns={'temperature': 'temperature'}).to_csv('temp_anual_real.csv', index=False)

print(output_data)