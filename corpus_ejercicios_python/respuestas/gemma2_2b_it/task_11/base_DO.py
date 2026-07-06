import pandas as pd

# Read input files
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Concatenate dataframes
df_combined = pd.concat(df_list, ignore_index=True)

# Select top 5 countries by GDP
df_top5 = df_combined.sort_values(by='gdp_usd', ascending=False).head(5)

# Write output to file
df_top5.to_csv('gdp_top5_output.csv', index=False)