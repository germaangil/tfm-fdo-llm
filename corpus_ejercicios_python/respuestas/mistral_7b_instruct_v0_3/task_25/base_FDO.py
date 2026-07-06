import csv
import numpy as np
from typing import Dict

def pearson_corr(data: np.ndarray) -> np.ndarray:
    # Compute Pearson correlation matrix
    n = data.shape[0]
    corr = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            x = data[i, :]
            y = data[j, :]
            corr[i, j] = np.corrcoef(x, y)[0, 1]
            corr[j, i] = corr[i, j]
    return corr

def generate_fdo_metadata(input_file: str, output_file: str) -> Dict:
    # Generate FDO metadata for both input and output files
    return {
        "conformsTo": "RO-Crate 1.1 (FAIR Digital Object / Research Object)",
        "identifier": {"PID": f"https://doi.org/10.24432/C5PC7J"},
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "name": f"Task 25 ({input_file.split('_')[1]} - correlation)",
        "description": f"Compute the Pearson correlation matrix of all columns. Output it with a 'feature' column (the row labels) plus one column per feature.",
        "creator": "German (UPM)",
        "keywords": [
            "FAIR Digital Objects",
            "Research Object",
            "LLM Benchmark",
            "Code Generation",
            "chemistry",
            "correlation"
        ],
        "scientific context": "chemistry / correlation",
        "domain metadata": {
            "dataset": "Wine (UCI)",
            "method": "pearson"
        },
        "file": {
            input_file: {
                "encodingFormat": "text/csv",
                "contentSize": len(open(input_file, 'rb').read()),
                "variables": [],
                "shape": (0, 0),
                "numericColumns": [],
                "hasMissingValues": False
            },
            output_file: {
                "encodingFormat": "text/csv",
                "contentSize": 0,
                "variables": [],
                "shape": (0, 0),
                "numericColumns": [],
                "categoricalColumns": ["feature"],
                "hasMissingValues": False
            }
        },
        "provenance": {
            "CreateAction": {
                "input": input_file,
                "output": output_file,
                "instrument": "Python Scientific Data Stack"
            }
        }
    }

def main():
    # Read input file
    with open('wine_input.csv',