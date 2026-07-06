import pandas as pd
import numpy as np
from pandas import Series
from pandas.core.groupby import groupby
from pandas.core.groupby import DataFrameGroupBy
from pandas.core.groupby import DataFrameGroupBy
import geopandas as gpd
import rioxarray as rx
import xarray as xr
import io
import csv

# Read input data
df = pd.read_csv("seattle_center_input.csv")

# Calculate the mean 'temp_max' for each month
df['temp_centered'] = df['temp_max'] - df['temp_max'].groupby(df['date'].dt.month).transform('mean')

# Write output data
df.to_csv("seattle_centered.csv", index=False)