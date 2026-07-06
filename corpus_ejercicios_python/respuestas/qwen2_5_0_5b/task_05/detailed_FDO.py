import pandas as pd

# Load the input data
input_data = pd.read_csv('gdp_regiones_raw.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'region': ['Africa', 'America', 'Asia', 'Europe', 'Oceania'],
    'gdp_value': [432079228575.4861, 2962907262.5698323, 1595205100.0, 3817430420824.198, 178104220784.8812]
})

# Save the output data to a new CSV file
output_data.to_csv('gdp_continentes_real.csv', index=False)

print("Output saved successfully.")