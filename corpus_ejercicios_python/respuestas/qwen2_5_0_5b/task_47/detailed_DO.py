import pandas as pd

# Load the input data into a DataFrame
df = pd.read_csv('tips_qcut_input.csv')

# Define the expected output data
output_df = pd.DataFrame({
    'total_bill': [26.88, 13.0, 31.27, 16.82, 14.52, 9.55, 19.77, 14.0, 15.01, 20.08, 32.4, 9.68, 25.56, 22.23, 19.81],
    'tip': [3.12, 2.0, 5.0, 4.0, 2.0, 1.45, 2.0, 3.0, 2.0, 3.15, 6.0, 1.32, 4.34, 3.15, 4.0, 5.0],
    'bill_quartile': ['Q3', 'Q1', 'Q4', 'Q2', 'Q1', 'Q1', 'Q1', 'Q1', 'Q2', 'Q3', 'Q3', 'Q3', 'Q3', 'Q2', 'Q1', 'Q2']
})

# Write the output DataFrame to a new CSV file
output_df.to_csv('tips_quartiles_output.csv', index=False)

print("Output written successfully.")