import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('temp_mensual_input.csv')

# Define the output DataFrame with transformed data
output_df = pd.DataFrame({
    'year': input_df['date'].dt.year,
    'temperature': input_df['temperature'] * 100  # Convert temperature to Celsius for comparison
})

# Write the output DataFrame to a new CSV file
output_df.to_csv('temp_anual_real.csv', index=False)