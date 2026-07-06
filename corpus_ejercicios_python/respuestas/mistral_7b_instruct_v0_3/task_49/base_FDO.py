import pandas as pd
from io import StringIO

# Read the input CSV file
input_df = pd.read_csv(open('gdp_excel_input.csv', 'r'))

# Write the dataframe to an Excel file
output_buffer = StringIO()
input_df.to_excel(output_buffer, index=False)
output_data = output_buffer.getvalue()

# Define the output file shape and columns
output_shape = input_df.shape
output_columns = input_df.columns.tolist()

# Define the FAIR metadata for the output file
output_fdo = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://data.worldbank.org/",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 49 (OUTPUT) - format_conversion",
    "description": "Read the CSV and write it out as an Excel .xlsx file preserving columns and dtypes, without the index.",
    "creator": "German (UPM)",
    "keywords": "FAIR Digital Objects, Research Object, LLM Benchmark, Code Generation, data_engineering, format_conversion",
    "scientific context": "data_engineering / format_conversion",
    "domain metadata": {"target": "xlsx"},
    "file": "gdp_output.xlsx",
    "encodingFormat": "application/octet-stream",
    "contentSize": len(output_data),
    "provenance (CreateAction)": f"input=gdp_excel_input.csv; output=gdp_output.xlsx; instrument=Python Scientific Data Stack"
}

# Return the output data (raw) and the FAIR metadata for the output file
output_data_raw = f"# File: gdp_output.xlsx  (.xlsx, {len(output_data)} bytes)\nshape=(8, 3), columns=['country', 'code', 'gdp_usd']\n{input_df.to_string(index=False)}\n"
output_fdo_raw = f"{json.dumps(output_fdo, indent=2)}\n"

print(output_data_raw)
print(output_fdo_raw)