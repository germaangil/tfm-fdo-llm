import pandas as pd

# Read input CSV files
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Concatenate the dataframes
df_combined = pd.concat(df_list, ignore_index=True)

# Write the output CSV file
df_combined.to_csv('gdp_filter_output.csv', index=False)