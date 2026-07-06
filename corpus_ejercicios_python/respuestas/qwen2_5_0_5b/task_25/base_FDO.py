import pandas as pd

# Read the input CSV file
wine_input = pd.read_csv('wine_input.csv')

# Transform the data to match the expected output format
wine_corr = wine_input.copy()
wine_corr.columns = ['feature'] + [f'{col}_corr' for col in wine_corr.columns[1:]]

# Calculate the Pearson correlation matrix
correlation_matrix = wine_corr.corr()

# Save the result to a new CSV file
correlation_output = pd.DataFrame(correlation_matrix.values, columns=wine_corr.columns[:-1], index=wine_corr.columns[:-1])
correlation_output.to_csv('wine_corr.csv', index=False)

print("Output file saved successfully.")