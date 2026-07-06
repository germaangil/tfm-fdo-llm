import pandas as pd

# Read the input CSV file
df = pd.read_csv("sunspots_input.csv")

# Calculate the year-over-year difference
df['diff'] = df['SUNACTIVITY'].diff()
df.fillna(value=np.nan, inplace=True)

# Write the output CSV file
df.to_csv("sunspots_diff.csv", index=False)