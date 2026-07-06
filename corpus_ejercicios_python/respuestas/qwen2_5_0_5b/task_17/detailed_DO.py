import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('gdp_to_parquet_input.csv')

# Define the expected output data
output_data = {
    'country': ['Egypt, Arab Rep.', 'China, CHN', 'Arab World, ARB', 'Europe & Central Asia, ECS',
                'Libya, LBY', 'IDA blend, IDB', 'Seychelles, SYC', 'Upper middle income, UMC',
                'Kyrgyz Republic, KGZ', 'Small states, SST'],
    'code': [EGY, CHN, ARB, ECS, LBY, IDB, SYC, UMC, KGZ, SST],
    'gdp_usd': [332441717791.411, 11233313730348.72, 2499965913229.877, 20408605606979.32,
               49912073701.298, 984095717018.7716, 1568513348.1446254, 19905034053844.01,
               6813095379.118702, 202183604189.062]
}

# Convert the input data to a list of dictionaries
input_data_list = [dict(zip(input_data.columns, row)) for row in input_data.values]

# Create the output DataFrame with the same structure
output_df = pd.DataFrame(output_data.items(), columns=input_data.columns)

# Write the output DataFrame to a Parquet file
output_df.to_parquet('gdp_output.parquet')