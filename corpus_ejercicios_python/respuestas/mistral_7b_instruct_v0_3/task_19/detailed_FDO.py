import pandas as pd

# Read the input file
input_df = pd.read_csv('iris_filter_input.csv')

# Filter the dataframe based on the condition
output_df = input_df[input_df['species'] == 'setosa']

# Write the output file
output_df.to_csv('iris_setosa.csv', index=False)