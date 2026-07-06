import pandas as pd

# Read input data
input_files = [f for f in os.listdir('.') if f.endswith('.csv')]
df_list = []
for file in input_files:
    df = pd.read_csv(file)
    df_list.append(df)

# Select top 10 rows
top_10_df = df_list[0].sort_values(by=['method', 'number'], ascending=[True, True])
top_10_df = top_10_df.head(10)

# Write output data
top_10_df.to_csv('planets_top10.csv', index=False)