import pandas as pd

# Load the input data into a DataFrame
df = pd.read_csv('planets_rank_input.csv')

# Create a new DataFrame with the top 10 rows of the original DataFrame
top_10_df = df.head(10)

# Save the top 10 rows to a CSV file
top_10_df.to_csv('planets_top10.csv', index=False)