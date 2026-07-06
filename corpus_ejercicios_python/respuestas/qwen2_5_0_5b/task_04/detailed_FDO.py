import pandas as pd

# Load the input data
input_data = pd.read_csv('temp_mensual_input.csv')

# Define the expected output data
output_data = {
    'year': [int(x.split('-')[0]) for x in input_data['date']],
    'temperature': [float(x) for x in input_data['temperature']]
}

# Convert the input data to DataFrame
df_input = pd.DataFrame(input_data)

# Create the output DataFrame with the same structure
df_output = pd.DataFrame(output_data, index=[0])

# Concatenate the two DataFrames
output_df = pd.concat([df_input, df_output], axis=1)

# Save the output DataFrame to a CSV file
output_df.to_csv('temp_anual_real.csv', index=False)