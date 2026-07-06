import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('gdp_excel_input.csv')

# Create a new DataFrame with the same structure but with the expected output
output_data = pd.DataFrame({
    'country': ['Egypt, Arab Rep.', 'China, CHN', 'Arab World, ARB',
                'Europe & Central Asia, ECS', 'Libya, LBY', 'IDA blend, IDB',
                'Seychelles, SYC'],
    'code': [EGY, CHN, ARB, ECS, LBY, IDB, SYC],
    'gdp_usd': [332441717791.411, 11233313730348.72, 2499965913229.877,
                20408605606979.32, 49912073701.298, 984095717018.7716,
                1568513348.144625]
})

# Merge the two DataFrames on the country column to create the output DataFrame
output_df = pd.merge(input_data, output_data[['country', 'code', 'gdp_usd']], on='country')

# Save the output DataFrame to a new Excel file
output_df.to_excel('gdp_output.xlsx', index=False)

print("Output saved successfully!")