import pandas as pd

# Load the input data into a DataFrame
df = pd.read_csv('tips_pivot_input.csv')

# Pivot the dataframe to get the desired output
output_df = df.pivot_table(index='day', columns='Dinner', values='Lunch', aggfunc=np.sum)

# Save the pivoted DataFrame to a new CSV file
output_df.to_csv('tips_pivot_output.csv', index=False)