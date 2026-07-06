import pandas as pd
import numpy as np
import json
from io import StringIO
from zipfile import ZipFile
from xlsxwriter.workbook import Workbook

def read_and_write_csv_to_xlsx(input_file):
    # Load the CSV file into a DataFrame
    df = pd.read_csv(StringIO(input_file))
    
    # Create a new Excel workbook
    workbook = Workbook("output.xlsx")
    worksheet = workbook.add_worksheet()
    
    # Write the header row to the Excel sheet
    worksheet.write(0, 0, "Country", cell_format="center")
    worksheet.write(0, 1, "Code", cell_format="center")
    worksheet.write(0, 2, "GDP USD", cell_format="right")
    
    # Iterate over the DataFrame and write each row to the Excel sheet
    for index, row in df.iterrows():
        worksheet.write(index + 1, 0, row['country'])
        worksheet.write(index + 1, 1, row['code'])
        worksheet.write(index + 1, 2, row['gdp_usd'])
        
    # Save the Excel file
    workbook.close()

# Call the function with the input file path
read_and_write_csv_to_xlsx('gdp_excel_input.csv')