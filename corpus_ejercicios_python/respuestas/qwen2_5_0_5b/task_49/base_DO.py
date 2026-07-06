import pandas as pd

# Read the input CSV file
input_file = "gdp_excel_input.csv"
df_input = pd.read_csv(input_file)

# Create an empty DataFrame to store the transformed data
df_output = pd.DataFrame(columns=df_input.columns)

# Loop through each row of the input DataFrame
for index, row in df_input.iterrows():
    # Transform the country name and GDP value
    transformed_country = f"{row['country']}, {row['code']}"
    transformed_gdp = float(row['gdp_usd'])
    
    # Append the transformed data to the output DataFrame
    df_output = df_output.append({
        'country': transformed_country,
        'code': row['code'],
        'gdp_usd': transformed_gdp
    }, ignore_index=True)

# Write the output DataFrame back to a new Excel file
output_file = "gdp_output.xlsx"
df_output.to_excel(output_file, index=False)