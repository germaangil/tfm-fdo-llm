import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('mpg_onehot_input.csv', header=None)

# Rename the columns
input_df.columns = ['name', 'origin', 'mpg']

# Create new columns for each unique 'origin' value
origins = input_df['origin'].unique()
input_df[f'origin_{origins[0]}'] = (origins[0] != input_df['origin']).astype(int)
for origin in origins[1:]:
    input_df[f'origin_{origin}'] = (origin != input_df['origin']).astype(int)

# Drop the original 'origin' column
input_df = input_df.drop('origin', axis=1)

# Write the output CSV file
output_df = input_df[['name', 'mpg'] + list(input_df.columns)[3:]]
output_df.columns = ['name', 'mpg'] + [f'origin_{col[5:]}' for col in output_df.columns[3:]]
output_df.to_csv('mpg_onehot.csv', index=False)