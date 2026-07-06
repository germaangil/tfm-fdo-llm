import pandas as pd

# Load the input data into a DataFrame
df = pd.read_csv('tips_agg_input.csv')

# Create a new CSV file with the expected output
output_file = 'tips_by_day.csv'
df.to_csv(output_file, index=False)

print(f"Output saved to {output_file}")