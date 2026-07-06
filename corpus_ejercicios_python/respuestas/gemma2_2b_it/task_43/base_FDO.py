import pandas as pd

# Read the input CSV file
iowa_input = pd.read_csv("iowa_input.csv")

# Calculate the cumulative sum of 'net_generation'
iowa_input['cumulative'] = iowa_input['net_generation'].cumsum()

# Rename the 'cumulative' column
iowa_input.rename(columns={'net_generation': 'net_generation'}, inplace=True)

# Write the output CSV file
iowa_input.to_csv("iowa_cumulative.csv", index=False)