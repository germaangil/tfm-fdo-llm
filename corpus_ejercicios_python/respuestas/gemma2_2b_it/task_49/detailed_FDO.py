import pandas as pd
import numpy as np
from pandas.io.excel import ExcelWriter
from pandas.io.formats.excel import ExcelWriter

# Read the input CSV file
df = pd.read_csv("gdp_excel_input.csv")

# Write the output Excel file
with ExcelWriter("gdp_output.xlsx") as writer:
    df.to_excel(writer, sheet_name="Sheet1", index=False)