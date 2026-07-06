import pandas as pd

# Read the input CSV file
input_file = 'titanic_ct_input.csv'
df_input = pd.read_csv(input_file)

# Transform the data to create the desired output format
output_file = 'titanic_crosstab.csv'
df_output = df_input.pivot_table(index='class', values='survived', aggfunc='count')

# Write the transformed DataFrame to the output CSV file
with open(output_file, 'w') as f:
    f.write(df_output.to_string(index=False))