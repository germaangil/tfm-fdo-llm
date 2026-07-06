import csv
import os
from typing import List

def read_fdo(file_path: str) -> dict:
    with open(file_path, 'r') as f:
        lines = [line for line in f]

    # Find the lines that contain the FDO metadata
    metadata_lines = [line for line in lines if line.startswith('conformsTo')]

    # Extract the metadata from the lines
    metadata = {}
    for line in metadata_lines:
        key, value = line.strip().split(': ')
        metadata[key] = value

    return metadata

def write_fdo(file_path: str, metadata: dict):
    with open(file_path, 'w') as f:
        for key, value in metadata.items():
            f.write(f'{key}: {value}\n')

def read_csv(file_path: str) -> List[List[str]]:
    with open(file_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        data = list(reader)

    return data

def write_csv(file_path: str, data: List[List[str]], header: List[str]):
    with open(file_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)

def drop_rows_with_missing_mass(data: List[List[str]]) -> List[List[str]]:
    return [row for row in data if not float('nan') in row[4]]

def main():
    input_file = 'planets_clean_input.csv'
    output_file = 'planets_clean.csv'

    # Read the input FDO
    input_fdo_path = input_file + '.fdo'
    input_fdo = read_fdo(input_fdo_path)

    # Read the input data
    data = read_csv(input_file)

    # Drop the rows with missing 'mass'
    data = drop_rows_with_missing_mass(data)

    # Write the output FDO
    output_fdo_path = output_file + '.fdo'
    write_fdo(output_fdo_path, {**input_fdo, 'hasMissingValues': False})

    # Write the output data
    write_csv(output_file, data, ['method', 'number', 'orbital_period', 'mass', 'distance', 'year'])

if __name__ == '__main__':
    main()