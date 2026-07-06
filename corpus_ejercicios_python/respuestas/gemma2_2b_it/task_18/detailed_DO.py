import pandas as pd
import numpy as np

# Read input data
iris_data = pd.read_csv('iris_input.csv')

# Calculate species means
iris_species_means = iris_data.groupby('species').mean()

# Write output data
iris_species_means.to_csv('iris_species_means.csv', index=False)