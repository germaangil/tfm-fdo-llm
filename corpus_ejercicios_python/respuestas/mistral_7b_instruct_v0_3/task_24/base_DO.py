import pandas as pd

# Read the input file
input_df = pd.read_csv('bcancer_input.csv', header=None)

# Calculate the mean, standard deviation, min, and max for each column
stats_df = input_df.describe(percentiles=[None, .5, .9])

# Rename the columns to match the expected output format
stats_df = stats_df.rename(columns={
    'count': 'column',
    'mean': 'mean',
    'std': 'std',
    '50%': 'median',
    '75%': 'quantile_75',
    '90%': 'quantile_90',
    '95%': 'quantile_95',
    'max': 'max'
})

# Drop the unnecessary columns
stats_df = stats_df.drop(['count', 'quantile_75', 'quantile_90', 'quantile_95'], axis=1)

# Set the shape and columns of the output DataFrame
stats_df.shape = (3, 5)
stats_df.columns = ['column', 'mean', 'std', 'min', 'max']

# Write the output file
stats_df.to_csv('bcancer_stats.csv', index=False)