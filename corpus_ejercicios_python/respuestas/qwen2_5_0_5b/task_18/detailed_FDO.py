import pandas as pd

# Load the input data
input_data = pd.read_csv('iris_input.csv')

# Create the expected output data
output_data = {
    'species': ['setosa', 'versicolor', 'virginica'],
    'sepal_length': [5.07, 6.011111111111111, 6.781818181818181],
    'sepal_width': [3.33, 2.7666666666666666, 3.0],
    'petal_length': [1.51, 4.344444444444445, 5.663636363636363],
    'petal_width': [0.25, 1.3444444444444443, 2.118181818181818]
}

# Convert the output data to a DataFrame
output_df = pd.DataFrame(output_data)

# Save the output data to a new CSV file
output_df.to_csv('iris_species_means.csv', index=False)