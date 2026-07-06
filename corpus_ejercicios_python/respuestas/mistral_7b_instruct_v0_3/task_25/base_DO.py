import pandas as pd

# Read the input file
input_df = pd.read_csv('wine_input.csv', header=None)

# Calculate the correlation matrix
corr_matrix = input_df.corr()

# Extract the column names
columns = input_df.columns.tolist()
columns.insert(0, 'feature')

# Create a new DataFrame with the correlation matrix and column names
output_df = pd.DataFrame(data=corr_matrix, columns=columns)

# Write the output DataFrame to a CSV file
output_df.to_csv('wine_corr.csv', index=False)