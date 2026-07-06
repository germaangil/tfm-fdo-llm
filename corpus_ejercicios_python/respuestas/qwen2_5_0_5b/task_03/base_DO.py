import pandas as pd

# Read the input data from the first file
input_data = pd.read_csv('temp_diaria_real.csv')

# Write the transformed data to the second file
output_file = 'temp_mensual_real.csv'
output_df = input_data.copy()
output_df['date'] = pd.to_datetime(output_df['date'])
output_df.set_index('date', inplace=True)

# Save the output DataFrame to the new file
output_df.to_csv(output_file, index=False)