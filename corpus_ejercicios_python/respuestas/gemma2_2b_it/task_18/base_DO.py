import pandas as pd

# Read input CSV files
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Combine dataframes
combined_df = pd.concat(df_list, ignore_index=True)

# Create output CSV
combined_df.to_csv('iris_species_means.csv', index=False)