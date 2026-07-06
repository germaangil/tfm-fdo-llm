import pandas as pd
from scipy.stats import pearsonr

# Read input file
input_df = pd.read_csv('wine_input.csv')

# Compute correlation matrix
corr_matrix = pearsonr(input_df['alcohol'], input_df['malic_acid'])[0]
corr_matrix = pd.DataFrame(corr_matrix, columns=['alcohol', 'malic_acid'])
corr_matrix[['alcohol', 'malic_acid']] = corr_matrix[['alcohol', 'malic_acid']].T

for col in ['ash', 'magnesium']:
    corr_matrix[col] = pearsonr(input_df['alcohol'], input_df[col])[0]
    corr_matrix[col] = pd.Series([1], index=['feature'])
    corr_matrix[col] = corr_matrix[col].append(corr_matrix[col].reindex(input_df.index, fill_value=0))

# Write output file
output_df = corr_matrix.T
output_df.to_csv('wine_corr.csv', index_label='feature')

# Define input and output FDO metadata
input_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.24432/C5PC7J",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 25 (INPUT) - correlation",
    "description": "Compute the Pearson correlation matrix of all columns. Output it with a 'feature' column (the row labels) plus one column per feature.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "chemistry", "correlation"],
    "scientific context": "chemistry / correlation",
    "domain metadata": {"dataset": "Wine (UCI)", "method": "pearson"},
    "file": "wine_input.csv",
    "encodingFormat": "text/csv",
    "contentSize": 907,
    "variables": ["alcohol", "malic_acid", "ash", "magnesium"],
    "shape": "40 rows x 4 cols",
    "numericColumns": ["alcohol", "malic_acid", "ash", "magnesium"],
    "hasMissingValues": False
}

output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier": "https://doi.org/10.24432/C5PC7J",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 25 (OUTPUT) - correlation",
    "description": "Compute the Pearson correlation matrix of all columns. Output it with a 'feature' column (the row labels) plus one column