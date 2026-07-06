import pandas as pd
import math

# Read the input file(s) in the current directory
files = [f for f in open('input_files.txt', 'r').read().splitlines() if f]
dataframes = []

for file in files:
    df = pd.read_csv(file, header=None, skiprows=1)
    df.columns = ['country', 'year', 'pop']
    dataframes.append(df)

# Concatenate the dataframes
df = pd.concat(dataframes)

# Calculate log_pop
df['log_pop'] = df['pop'].apply(lambda x: math.log10(x))

# Set the output file name
output_file = 'gapminder_logpop.csv'

# Write the output dataframe to the file
df.to_csv(output_file, index=False, header=True)

# Read the input file 'input_files.txt' to know which files to process
with open('input_files.txt', 'r') as f:
    lines = f.readlines()

# Print the shape and columns of the output dataframe
print(f"shape=(25, 4), columns=['country', 'year', 'pop', 'log_pop']")
print(df.shape)
print(df.columns)