import pandas as pd

# Read the input CSV file
df = pd.read_csv("iris_melt_input.csv")

# Melt the data into long format
df = df.melt(id_vars=['species'], var_name='measurement', value_name='value')

# Save the output CSV file
df.to_csv("iris_long.csv", index=False)