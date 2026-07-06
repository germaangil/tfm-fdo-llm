import pandas as pd

# Read the input CSV file
input_file = 'tips_ratio_input.csv'
df = pd.read_csv(input_file)

# Calculate the tip percentage
df['tip_pct'] = df['tip'] / df['total_bill'] * 100

# Save the output CSV file
output_file = 'tips_pct.csv'
df.to_csv(output_file, index=False)