import pandas as pd
import numpy as np

# Read input data
titanic_ct_df = pd.read_csv('titanic_ct_input.csv')

# Create the output dataframe
titanic_crosstab_df = titanic_ct_df.pivot_table(index=['survived'], columns=['class'], values='class')

# Write output to file
titanic_crosstab_df.to_csv('titanic_crosstab.csv', index=False)