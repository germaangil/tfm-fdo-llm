import csv
import os

def get_csv_files(directory):
    files = []
    for entry in os.scandir(directory):
        if entry.is_file() and entry.name.endswith(".csv"):
            files.append(entry.name)
    return files

def read_csv_and_filter(file_name):
    with open(file_name, 'r') as csvfile:
        csv_reader = csv.reader(csvfile)
        header = next(csv_reader)  # Skip the header row
        data = [row for row in csv_reader]

    # Sort the data by gdp_usd in descending order and select the top N rows
    data.sort(key=lambda row: float(row[1]), reverse=True)
    return data

def write_csv_file(data, output_file_name):
    with open(output_file_name, 'w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerow(data[0])  # Write the header row
        csv_writer.writerows(data[1:])  # Write the data rows

# Main function
if __name__ == "__main__":
    input_files = get_csv_files(".")
    output_file = "gdp_filter_output.csv"

    # Filter the data and write the output file
    filtered_data = read_csv_and_filter("gdp_filter_input.csv")
    write_csv_file(filtered_data, output_file)