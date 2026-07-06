import pandas as pd

# Input data file path
input_file = "temp_diaria_real.csv"

# Output data file path
output_file = "temp_mensual_real.csv"

# Read the input file into a DataFrame
diaria_df = pd.read_csv(input_file)

# Create a new DataFrame with the same structure but with the temperature values from the input file
mensual_df = diaria_df.set_index('date').resample('M').mean()

# Save the result to the output file
mensual_df.to_csv(output_file, index=False)