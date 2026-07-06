import pandas as pd

# Read input CSV files
input_files = ['airpassengers_input.csv']
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Concatenate dataframes
df_wide = pd.concat(df_list, ignore_index=True)

# Write output CSV
df_wide.to_csv('airpassengers_wide.csv', index=False)