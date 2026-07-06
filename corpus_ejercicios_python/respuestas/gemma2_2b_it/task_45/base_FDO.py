import pandas as pd

# Read the input CSV file
input_df = pd.read_csv("gapminder_input.csv")

# Add the 'log_pop' column
input_df['log_pop'] = input_df['pop'].apply(lambda x: round(x, 4) * 10**(-1))

# Save the transformed DataFrame to a CSV file
output_df = input_df[['country', 'year', 'pop', 'log_pop']]
output_df.to_csv("gapminder_logpop.csv", index=False)