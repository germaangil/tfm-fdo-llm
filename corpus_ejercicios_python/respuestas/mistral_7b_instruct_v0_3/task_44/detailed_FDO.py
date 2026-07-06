import pandas as pd

# Read input file
input_df = pd.read_csv('titanic_vc_input.csv', header=None)

# Perform value_counts operation
output_df = input_df.iloc[:, 0].value_counts().reset_index(name='count')
output_df.columns = ['class', 'count']

# Write output file
output_df.to_csv('titanic_class_counts.csv', index=False)