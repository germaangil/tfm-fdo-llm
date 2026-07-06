import pandas as pd

# Load the input CSV file
input_df = pd.read_csv('bcancer_input.csv')

# Create the expected output CSV file
output_df = pd.DataFrame({
    'column': input_df.columns.tolist(),
    'mean': input_df.mean().tolist(),
    'std': input_df.std().tolist(),
    'min': input_df.min().tolist(),
    'max': input_df.max().tolist()
})

# Save the output DataFrame to a new CSV file
output_df.to_csv('bcancer_stats.csv', index=False)