import pandas as pd

# Read the input CSV file
input_file = "mpg_clean_input.csv"
df_input = pd.read_csv(input_file)

# Write the transformed data to an output CSV file
output_file = "mpg_clean_output.csv"
df_output = df_input.copy()
df_output.columns = ['name', 'horsepower', 'mpg']

# Save the DataFrame to the new CSV file
df_output.to_csv(output_file, index=False)
print(f"Output saved to {output_file}")