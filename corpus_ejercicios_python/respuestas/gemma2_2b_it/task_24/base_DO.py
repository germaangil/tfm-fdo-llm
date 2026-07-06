import pandas as pd

# Read input CSV files
input_files = ['bcancer_input.csv']
df_list = []
for file in input_files:
  df = pd.read_csv(file)
  df_list.append(df)

# Combine dataframes
df_combined = pd.concat(df_list, ignore_index=True)

# Create output CSV
df_combined.to_csv('bcancer_stats.csv', index=False)