import pandas as pd

# Read the input file
input_df = pd.read_csv('mpg_onehot_input.csv', header=None)
input_df.columns = ['name', 'origin', 'mpg']

# One-hot encode the 'origin' column
onehot_df = pd.get_dummies(input_df, columns=['origin'])
onehot_df.columns = ['name', 'mpg', 'origin_europe', 'origin_japan', 'origin_usa']

# Write the output file
onehot_df.to_csv('mpg_onehot.csv', index=False)