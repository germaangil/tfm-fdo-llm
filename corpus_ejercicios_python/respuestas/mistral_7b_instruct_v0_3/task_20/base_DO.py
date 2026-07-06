import csv
import os

def clean_data(data):
    cleaned_data = []
    shape = (len(data), len(data[0]))
    columns = data[0]

    for row in data:
        if not row:
            row = [None] * len(columns)
        cleaned_data.append(row)

    return shape, columns, cleaned_data

def main():
    input_file = "penguins_input.csv"
    output_file = "penguins_clean.csv"

    with open(input_file, mode="r") as input_csv, open(output_file, mode="w", newline="") as output_csv:
        reader = csv.reader(input_csv)
        data = list(reader)

        shape, columns, cleaned_data = clean_data(data)

        writer = csv.writer(output_csv)
        writer.writerows(cleaned_data)

if __name__ == "__main__":
    main()