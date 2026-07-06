import pandas as pd
import numpy as np

# Read input data
iris_df = pd.read_csv("iris_input.csv")

# Calculate species means
iris_species_means = iris_df.groupby("species")["sepal_length", "sepal_width", "petal_length", "petal_width"].mean()

# Write output data
iris_species_means.to_csv("iris_species_means.csv", index=False)