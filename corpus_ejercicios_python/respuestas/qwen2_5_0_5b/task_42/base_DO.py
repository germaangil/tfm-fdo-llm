import pandas as pd

def transform_and_write(input_file_path, output_file_path):
    # Read the input CSV file
    df = pd.read_csv(input_file_path)

    # Transform the data to match the expected output format
    transformed_df = df.set_index('date').apply(lambda x: x.apply(lambda y: y if isinstance(y, float) else None).fillna(0)).reset_index()

    # Write the transformed DataFrame to an output CSV file
    transformed_df.to_csv(output_file_path, index=False)

# Example usage:
transform_and_write('seattle_fill_input.csv', 'seattle_filled.csv')