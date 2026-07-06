import pandas as pd

# Read the input data
df = pd.read_csv("mpg_agg_input.csv")

# Calculate the mean MPG for each origin
mean_mpg = df.groupby("origin")["mpg"].mean()

# Create the output DataFrame
output_df = pd.DataFrame({"origin": mean_mpg.index, "mpg": mean_mpg.values})

# Save the output to a CSV file
output_df.to_csv("mpg_by_origin.csv", index=False)