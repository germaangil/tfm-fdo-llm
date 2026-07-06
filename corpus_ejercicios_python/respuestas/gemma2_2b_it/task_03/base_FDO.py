import pandas as pd

# Read the input CSV file
df = pd.read_csv("temp_diaria_real.csv")

# Group the data by month and calculate the average temperature
df_monthly = df.groupby(pd.Grouper(key='date', freq='M')).mean()

# Write the output CSV file
df_monthly.to_csv("temp_mensual_real.csv", index=False)