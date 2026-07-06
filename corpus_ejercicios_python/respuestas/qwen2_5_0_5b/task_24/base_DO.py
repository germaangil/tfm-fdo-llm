import pandas as pd

# Read the input CSV file
input_file = "bcancer_input.csv"
data = pd.read_csv(input_file)

# Write the transformed data to an output CSV file
output_file = "bcancer_stats.csv"
data.to_csv(output_file, index=False)