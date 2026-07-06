import pandas as pd
import openpyxl

# Read the input CSV file
df = pd.read_csv("gdp_excel_input.csv")

# Write the data to an Excel file
wb = openpyxl.Workbook()
sheet = wb.active
sheet['A1'] = 'country'
sheet['B1'] = 'code'
sheet['C1'] = 'gdp_usd'

for i in range(1, len(df)):
    sheet['A'+str(i)] = df['country'][i]
    sheet['B'+str(i)] = df['code'][i]
    sheet['C'+str(i)] = df['gdp_usd'][i]

wb.save("gdp_output.xlsx")