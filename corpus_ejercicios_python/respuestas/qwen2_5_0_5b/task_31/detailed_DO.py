import pandas as pd

# Load the input data into a DataFrame
df = pd.read_csv('tips_ratio_input.csv')

# Define the output file name
output_file_name = 'tips_pct.csv'

# Create a new DataFrame with the same structure but with the correct column names and order
output_df = df.rename(columns={'total_bill': 'total_bill', 'tip': 'tip', 'sex': 'sex', 'smoker': 'smoker', 'day': 'day', 'time': 'time', 'size': 'size', 'tip_pct': 'tip_pct'})

# Save the output DataFrame to a CSV file
output_df.to_csv(output_file_name, index=False)

print(f"Output saved to {output_file_name}")