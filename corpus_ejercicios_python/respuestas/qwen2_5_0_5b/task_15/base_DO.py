import pandas as pd

def transform_and_write(input_file, output_file):
    # Read the input CSV file
    df = pd.read_csv(input_file)

    # Transform the data to match the expected output format
    transformed_df = df.copy()
    transformed_df['date'] = pd.to_datetime(df['date'])
    transformed_df['min'] = transformed_df['temperature'].min()
    transformed_df['max'] = transformed_df['temperature'].max()

    # Write the transformed DataFrame to the output CSV file
    transformed_df.to_csv(output_file, index=False)

# Example usage:
transform_and_write('temp_minmax_input.csv', 'temp_minmax_output.csv')