import csv
import numpy as np

def calculate_centered_temp(temp_max, mean):
    return temp_max - mean

def main():
    input_file = "seattle_center_input.csv"
    output_file = "seattle_centered.csv"

    with open(input_file, mode="r") as input_csv, open(output_file, mode="w", newline="") as output_csv:
        input_reader = csv.reader(input_csv)
        output_writer = csv.writer(output_csv)

        # Read the header and first row of the input CSV
        header = next(input_reader)
        data = list(input_reader)

        # Calculate the mean of the temperatures
        data_temp_max = [row[1] for row in data]
        mean = np.mean(data_temp_max)

        # Add a new column to the data with the centered temperatures
        data_centered = [(row[0], row[1], calculate_centered_temp(row[1], mean)) for row in data]

        # Write the header and data to the output CSV
        output_writer.writerow(header + ['temp_centered'])
        output_writer.writerows(data_centered)

if __name__ == "__main__":
    main()