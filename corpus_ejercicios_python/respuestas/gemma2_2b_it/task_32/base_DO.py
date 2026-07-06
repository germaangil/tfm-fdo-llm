import pandas as pd

# Read input CSV file
input_file = 'tips_pivot_input.csv'
df = pd.read_csv(input_file)

# Pivot the data
df_pivot = df.pivot(index='day', columns=['Dinner', 'Lunch'], values='total_bill')

# Write output CSV file
output_file = 'tips_pivot.csv'
df_pivot.to_csv(output_file, index=False)