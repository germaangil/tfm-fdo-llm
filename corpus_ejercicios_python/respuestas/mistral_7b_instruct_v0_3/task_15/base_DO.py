import csv
from collections import defaultdict
from datetime import datetime

def process_file(input_file, output_file):
    # Read the input file
    with open(input_file, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)  # Skip the header line
        data = list(reader)

    # Extract dates and temperatures
    dates = [datetime.strptime(date, '%Y-%m-%d') for date, _ in data]
    temperatures = [float(temp) for _ , temp in data]

    # Group data by month
    month_data = defaultdict(lambda: [0.0, 0.0])
    for date, temp in zip(dates, temperatures):
        month_data[date.strftime('%Y-%m')][1] = max(month_data[date.strftime('%Y-%m')][1], temp)
        month_data[date.strftime('%Y-%m')][0] = min(month_data[date.strftime('%Y-%m')][0], temp)

    # Calculate min and max for each month and year
    output_data = []
    for year, month in sorted(month_data.keys()):
        year_month = f"{year}-{month}"
        min_temp = month_data[year_month][0]
        max_temp = month_data[year_month][1]
        output_data.append(f"{year_month},{min_temp},{max_temp}")

    # Write the output file
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(output_data)

if __name__ == "__main__":
    process_file("temp_minmax_input.csv", "temp_minmax_output.csv")