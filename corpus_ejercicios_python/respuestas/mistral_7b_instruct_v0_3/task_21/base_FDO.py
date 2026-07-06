import csv
import pandas as pd

# Read the input file
input_data = pd.read_csv('penguins_mass_input.csv')

# Add a new column 'body_mass_kg' by dividing 'body_mass_g' by 1000
input_data['body_mass_kg'] = input_data['body_mass_g'] / 1000

# Write the output file
output_data = input_data[['species', 'island', 'bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g', 'sex', 'body_mass_kg']]
output_data.to_csv('penguins_mass_kg.csv', index=False)

# Define the FDO metadata for the input file
input_fdo_metadata = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://doi.org/10.5281/zenodo.3960218",
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "name": "Task 21 (INPUT) - unit_conversion",
    "description": "Add a column 'body_mass_kg' equal to 'body_mass_g' divided by 1000. Keep all original columns.",
    "creator": "German (UPM)",
    "keywords": ["FAIR Digital Objects", "Research Object", "LLM Benchmark", "Code Generation", "ecology", "unit_conversion"],
    "scientific context": "ecology / unit_conversion",
    "domain metadata": {"source_unit": "g", "target_unit": "kg"},
    "file": "penguins_mass_input.csv",
    "encodingFormat": "text/csv",
    "contentSize": 611,
    "variables": ["species", "island", "bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g", "sex"],
    "shape": "12 rows x 7 cols",
    "numericColumns": ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"],
    "categoricalColumns": ["species", "island", "sex"],
    "hasMissingValues": False
}

# Define the FDO metadata for the output file
output_fdo_metadata = {
    "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
    "identifier (PID)": "https://doi.org/10.5281/zenodo.3960218",
    "license": "https://creativecommons.org/licenses/by/