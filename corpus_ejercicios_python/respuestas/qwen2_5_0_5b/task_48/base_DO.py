import pandas as pd

def transform_and_write(input_file_path, output_file_path):
    # Read the input CSV file
    df = pd.read_csv(input_file_path)

    # Transform the data to center the temperature values
    centered_df = df.copy()
    for column in ['temp_max', 'temp_centered']:
        centered_df[column] -= centered_df[column].mean() / centered_df[column].std()

    # Write the transformed DataFrame to the output CSV file
    centered_df.to_csv(output_file_path, index=False)

# Example usage:
transform_and_write('seattle_center_input.csv', 'seattle_centered.csv')