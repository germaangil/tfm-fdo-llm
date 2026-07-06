import pandas as pd

input_file = 'gapminder_input.csv'
output_file = 'gapminder_logpop.csv'

# Read the input file
df = pd.read_csv(input_file)

# Calculate log_pop column
df['log_pop'] = np.log10(df['pop'])

# Write the output file
df.to_csv(output_file, index=False)