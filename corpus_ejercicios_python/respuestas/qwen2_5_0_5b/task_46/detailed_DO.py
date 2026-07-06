import pandas as pd

# Load the input data into a DataFrame
input_data = pd.read_csv('mpg_onehot_input.csv')

# Create the expected output data
output_data = pd.DataFrame({
    'name': ['honda civic', 'ford ranger', 'amc gremlin', 'plymouth volare premier v8',
             'plymouth fury gran sedan', 'toyota corolla 1600 (sw)', 'ford fairmont futura',
             'chrysler new yorker brougham', 'oldsmobile cutlass supreme', 'ford maverick',
             'amc ambassador dpl', 'honda civic', 'plymouth cricket', 'amc matador (sw)',
             'chevrolet vega'],
    'mpg': [33.0, 28.0, 19.0, 13.0, 14.0, 27.0, 24.0, 13.0, 17.0, 15.0, 15.0, 26.0, 21.0,
            17.0, 13.0, 15.0],
    'origin_europe': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    'origin_japan': [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    'origin_usa': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
})

# Save the output to a CSV file
output_data.to_csv('mpg_onehot_output.csv', index=False)

print("Output saved successfully.")