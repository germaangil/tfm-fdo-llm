import pandas as pd

# Read the input file
df = pd.read_csv('seattle_fill_input.csv', header=None, parse_dates=['date'], index_col='date')

# Fill missing values using forward fill
df.ffill(inplace=True)

# Write the output file
df.to_csv('seattle_filled.csv', index=True, date_format='%Y-%m-%d')