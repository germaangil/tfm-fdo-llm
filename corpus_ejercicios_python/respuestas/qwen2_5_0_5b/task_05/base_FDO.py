import pandas as pd

# Read the input data from the CSV file
input_data = pd.read_csv('gdp_regiones_raw.csv')

# Write the transformed data to the CSV file with the new column names
output_data = input_data.rename(columns={'country': 'region', 'region': 'gdp_value'})

# Save the output data back to the CSV file
output_data.to_csv('gdp_continentes_real.csv', index=False)