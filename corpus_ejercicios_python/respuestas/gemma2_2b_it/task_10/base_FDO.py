import pandas as pd

# Read the input CSV file
df = pd.read_csv("gdp_filter_input.csv")

# Calculate the median GDP value
median_gdp = df["gdp_usd"].median()

# Filter the DataFrame to keep only rows where GDP is above the median
filtered_df = df[df["gdp_usd"] > median_gdp]

# Write the filtered DataFrame to the output CSV file
filtered_df.to_csv("gdp_filter_output.csv", index=False)