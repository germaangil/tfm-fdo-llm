import pandas as pd
import numpy as np
from pandas.io.parsers import read_csv

wine_input = pd.read_csv("wine_input.csv")
wine_corr = pd.DataFrame(columns=['feature', 'alcohol', 'malic_acid', 'ash', 'magnesium'])
for i in range(len(wine_input)):
    wine_corr.loc[i] = [wine_input.iloc[i]['feature'], wine_input.iloc[i]['alcohol'], wine_input.iloc[i]['malic_acid'], wine_input.iloc[i]['ash'], wine_input.iloc[i]['magnesium']]
wine_corr.to_csv("wine_corr.csv", index=False)