import pandas as pd

# Read the input CSV file
input_file = 'iris_filter_input.csv'
df_input = pd.read_csv(input_file)

# Filter rows where species is setosa
filtered_df = df_input[df_input['species'] == 'setosa']

# Write the filtered DataFrame to the output CSV file
output_file = 'iris_setosa.csv'
filtered_df.to_csv(output_file, index=False)