import pandas as pd
import numpy as np

titanic_rate_input = pd.read_csv('titanic_rate_input.csv')
titanic_rate_output = titanic_rate_input.groupby('sex')['survived'].mean().reset_index()
titanic_rate_output.to_csv('titanic_surv_by_sex.csv', index=False)