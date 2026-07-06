import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('bcancer_input.csv', header=None)

# Calculate the mean, standard deviation, min, and max for each column
stats_df = input_df.describe().transpose()
stats_df.columns = ['column', 'mean', 'std', 'min', 'max']

# Write the output CSV file
stats_df.to_csv('bcancer_stats.csv', index=False)