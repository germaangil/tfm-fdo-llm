import pandas as pd

# Read the input data from the current directory
input_data = pd.read_csv('tips_pivot_input.csv')

# Write the transformed data to a new CSV file
output_file = 'tips_pivot_output.csv'
output_df = input_data.pivot_table(index='day', columns='Dinner', values='Lunch', aggfunc=pd.Series.sum)

# Save the output DataFrame to the specified output file
output_df.to_csv(output_file, index=False)