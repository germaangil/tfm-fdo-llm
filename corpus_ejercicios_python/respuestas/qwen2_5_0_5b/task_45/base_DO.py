import pandas as pd

# Read the input CSV file
input_file = "gapminder_input.csv"
data = pd.read_csv(input_file)

# Write the transformed data to a new CSV file
output_file = "gapminder_logpop.csv"
output_data = data[['country', 'year', 'pop', 'log_pop']].to_csv(output_file, index=False)

print(f"Output written to {output_file}")