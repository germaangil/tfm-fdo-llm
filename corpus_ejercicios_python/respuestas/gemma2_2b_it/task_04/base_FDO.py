import pandas as pd

# Read the input CSV file
df = pd.read_csv("temp_mensual_input.csv")

# Extract the year and temperature values
df['year'] = pd.to_datetime(df['date']).dt.year
df['temperature'] = df['temperature']

# Group by year and calculate the mean temperature
df_annual = df.groupby('year')['temperature'].mean().reset_index()

# Write the output CSV file
df_annual.to_csv("temp_anual_real.csv", index=False)