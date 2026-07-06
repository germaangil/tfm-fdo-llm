import pandas as pd

# Read input CSV file
df = pd.read_csv("gdp_excel_input.csv")

# Write output to Excel file
df.to_excel("gdp_output.xlsx", index=False)