import pandas as pd

input_file = 'titanic_vc_input.csv'
output_file = 'titanic_class_counts.csv'

# Read the input file
df = pd.read_csv(input_file, header=None)

# Perform the transformation
df[0] = df[0].map({'Third': 'Third', 'Second': 'Second', 'First': 'First'})
df[0] = df[0].value_counts().index
df[1] = df[0].map(df[0].value_counts())

# Write the output file
df.to_csv(output_file, index=False, header=True)