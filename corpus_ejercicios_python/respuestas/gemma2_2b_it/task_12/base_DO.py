import pandas as pd

# Read input CSV files
input_files = ['temp_dates_input.csv']
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Concatenate the dataframes
df_combined = pd.concat(df_list, ignore_index=True)

# Transform the data
df_combined = df_combined.rename(columns={'date': 'date', 'temperature': 'temperature'})
df_combined = df_combined.assign(year=df_combined['date'].dt.year, month=df_combined['date'].dt.month, day=df_combined['date'].dt.day)
df_combined = df_combined.reset_index(drop=True)

# Write the output CSV file
df_combined.to_csv('temp_dates_features.csv', index=False)