import pandas as pd

# Load the input CSV file
input_df = pd.read_csv('seattle_fill_input.csv')

# Create the expected output CSV file
output_df = pd.DataFrame({
    'date': input_df['date'].values,
    'temp_max': input_df['temp_max'].values
})

# Save the output DataFrame to a new CSV file
output_df.to_csv('seattle_filled.csv', index=False)