import pandas as pd

# Load the input CSV file
input_df = pd.read_csv('iowa_input.csv')

# Create the output DataFrame with the cumulative sum of 'net_generation'
output_df = pd.DataFrame({
    'year': input_df['year'],
    'source': input_df['source'],
    'net_generation': input_df['net_generation'].cumsum(),
    'cumulative': input_df['net_generation'].cumsum()
})

# Save the output DataFrame to a new CSV file
output_df.to_csv('iowa_cumulative.csv', index=False)