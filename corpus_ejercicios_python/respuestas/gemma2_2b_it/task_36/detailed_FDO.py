import pandas as pd
import numpy as np

titanic_ct_input = pd.read_csv("titanic_ct_input.csv")
titanic_crosstab = titanic_ct_input.pivot_table(index='survived', columns='class', values='class', aggfunc='count')
titanic_crosstab.to_csv("titanic_crosstab.csv", index=False)