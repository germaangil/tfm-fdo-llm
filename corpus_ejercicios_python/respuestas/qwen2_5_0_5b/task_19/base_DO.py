import pandas as pd

def transform_and_write(input_file, output_file):
    # Read the input CSV file
    df = pd.read_csv(input_file)

    # Transform the data to match the expected output format
    transformed_df = df.copy()
    transformed_df['species'] = ['setosa' if row[4] == 'setosa' else 'versicolor' for _, row in transformed_df.iterrows()]

    # Write the transformed DataFrame to the output CSV file
    transformed_df.to_csv(output_file, index=False)

# Example usage:
transform_and_write('iris_filter_input.csv', 'iris_setosa.csv')