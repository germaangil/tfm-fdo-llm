import pandas as pd

# Load the input data into a DataFrame
input_df = pd.read_csv('iris_melt_input.csv')

# Create a new DataFrame with the same structure but with the correct column names
output_df = pd.DataFrame(columns=input_df.columns)

# Iterate over the rows of the input DataFrame and append them to the output DataFrame
for index, row in input_df.iterrows():
    # Append the current row's values to the output DataFrame
    output_df.loc[index] = [row['species'], row['measurement'], row['value']]

# Save the output DataFrame to a CSV file
output_df.to_csv('iris_long.csv', index=False)