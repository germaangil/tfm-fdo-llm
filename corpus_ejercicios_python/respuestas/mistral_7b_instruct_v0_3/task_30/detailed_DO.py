import pandas as pd

# Read the input CSV file
input_file = 'tips_agg_input.csv'
data = pd.read_csv(input_file)

# Group the data by 'day' and calculate the average 'tip'
grouped_data = data.groupby('day')['tip'].mean()

# Create a new DataFrame with the grouped data
output_df = pd.DataFrame(grouped_data, columns=['tip'], index=grouped_data.index)

# Write the output DataFrame to a CSV file
output_file = 'tips_by_day.csv'
output_df.to_csv(output_file, index_label='day')