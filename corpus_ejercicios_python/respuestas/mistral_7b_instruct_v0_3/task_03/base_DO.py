import csv
from collections import defaultdict

def calculate_monthly_average(data):
    monthly_data = defaultdict(list)

    for date, temperature in data:
        month, year = date.split('-')[1], date.split('-')[0]
        monthly_data[f"{year}-{month}"].append(float(temperature))

    result = []
    for month, temperatures in monthly_data.items():
        total = sum(temperatures)
        average = total / len(temperatures)
        result.append((month, average))

    return result

def write_output_file(output_data):
    with open('temp_mensual_real.csv', 'w', newline='') as output_file:
        writer = csv.writer(output_file)
        writer.writerows(output_data)

def main():
    with open('temp_diaria_real.csv', 'r') as input_file:
        reader = csv.reader(input_file)
        header = next(reader)
        data = list(reader)

    output_data = calculate_monthly_average(data)
    output_data.insert(0, header)
    write_output_file(output_data)

if __name__ == "__main__":
    main()