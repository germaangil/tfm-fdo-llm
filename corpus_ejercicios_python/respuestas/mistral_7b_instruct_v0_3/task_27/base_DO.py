import csv
import re

def clean_data(row):
    # Clean the data by removing empty values and NaN
    cleaned_row = [value for value in row if value]
    return cleaned_row

def main():
    # Read the input file
    input_file = 'planets_clean_input.csv'
    with open(input_file, 'r') as f:
        reader = csv.reader(f)
        header_row = next(reader)  # Skip the header row
        data = [row for row in reader]

    # Process the data
    processed_data = []
    for row in data:
        cleaned_row = clean_data(row)
        if len(cleaned_row) == 6:  # Only include rows with all values
            processed_data.append(cleaned_row)

    # Calculate the new shape based on the processed data
    shape = (len(processed_data), len(header_row))

    # Write the output file
    output_file = 'planets_clean.csv'
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header_row)  # Write the header row
        writer.writerows(processed_data)  # Write the processed data

if __name__ == "__main__":
    main()