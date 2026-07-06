import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('seattle_center_input.csv')

# Perform group-by transformation on the 'date' column
output_df = input_df.groupby('date').apply(lambda x: x['temp_max'] - x['temp_max'].mean()).reset_index(name='temp_centered')

# Write the transformed DataFrame to a new CSV file
output_df.to_csv('seattle_centered.csv', index=False)