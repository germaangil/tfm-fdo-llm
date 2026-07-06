import pandas as pd
import numpy as np
from functools import partial
from operator import mediantheap

def filter_above_median(df):
    median = np.median(df['gdp_usd'])
    return df[df['gdp_usd'] > median]

input_file = 'gdp_filter_input.csv'
output_file = 'gdp_filter_output.csv'

data = pd.read_csv(input_file)
output = data.apply(partial(filter_above_median, data), axis=0)
output.to_csv(output_file, index=False)