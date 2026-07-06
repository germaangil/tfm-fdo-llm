import pandas as pd

# Read the input data
df = pd.read_csv("bcancer_input.csv")

# Create the output DataFrame
output_df = pd.DataFrame({
    "column": df.columns,
    "mean": df["mean radius"].mean(),
    "std": df["mean radius"].std(),
    "min": df["mean radius"].min(),
    "max": df["mean radius"].max()
})

# Write the output to a CSV file
output_df.to_csv("bcancer_stats.csv", index=False)