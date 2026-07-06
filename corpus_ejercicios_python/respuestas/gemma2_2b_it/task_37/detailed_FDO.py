import pandas as pd
import numpy as np

titanic_rate_df = pd.read_csv('titanic_rate_input.csv')
titanic_surv_by_sex = titanic_rate_df.groupby('sex')['survived'].mean().reset_index()
titanic_surv_by_sex.to_csv('titanic_surv_by_sex.csv', index=False)