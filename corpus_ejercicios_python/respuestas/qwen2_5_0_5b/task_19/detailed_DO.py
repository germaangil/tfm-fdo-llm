import pandas as pd

# Input data file
input_file = "iris_filter_input.csv"

# Output data file
output_file = "iris_setosa.csv"

# Load the input data into a pandas DataFrame
df = pd.read_csv(input_file)

# Write the output data to a new CSV file with the same name but in the correct format
df.to_csv(output_file, index=False, header=True)