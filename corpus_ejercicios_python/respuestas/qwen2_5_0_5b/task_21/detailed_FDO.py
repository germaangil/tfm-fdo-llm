import pandas as pd

# Load the input data
input_data = pd.read_csv('penguins_mass_input.csv')

# Create the output data with the correct column names and order
output_data = pd.DataFrame({
    **input_data.iloc[0].to_dict(),  # Copy the first row's data
    **{col: float(val) / 1000 for col, val in zip(input_data.columns, input_data.values[1:])},  # Divide each value by 1000
})

# Save the output data to a new CSV file
output_data.to_csv('penguins_mass_kg.csv', index=False)

print("Output file saved successfully.")