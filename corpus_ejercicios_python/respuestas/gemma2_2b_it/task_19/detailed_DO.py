import pandas as pd
import numpy as np

# Read input data
input_data = pd.read_csv('iris_filter_input.csv')

# Filter for setosa species
setosa_data = input_data[input_data['species'] == 'setosa']

# Save output data
setosa_data.to_csv('iris_setosa.csv', index=False)