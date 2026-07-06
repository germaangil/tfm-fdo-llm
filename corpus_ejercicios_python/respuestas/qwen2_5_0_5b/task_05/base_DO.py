import pandas as pd

# Read the input data from the current directory
input_data = pd.read_csv('gdp_regiones_raw.csv')

# Write the transformed data to a new CSV file with the same name but with different column names
output_data = input_data.rename(columns={'country': 'region', 'region': 'gdp_value'})

# Save the output data back to the current directory
output_data.to_csv('gdp_continentes_real.csv', index=False)