import pandas as pd

# Read the input CSV file
df = pd.read_csv("planets_filter_input.csv")

# Filter the DataFrame to keep only rows where 'method' is 'Transit'
df_filtered = df[df['method'] == 'Transit']

# Save the filtered DataFrame to a new CSV file
df_filtered.to_csv("planets_transit.csv", index=False)