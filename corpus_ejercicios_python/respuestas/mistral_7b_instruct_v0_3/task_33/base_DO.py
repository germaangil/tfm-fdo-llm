import csv
from statistics import mean

def read_csv(file_name):
    with open(file_name, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        data = [row for row in reader]
    return header, data

def write_csv(file_name, header, data):
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)

def calculate_avg_mpg_by_origin(data):
    groups = {row[1]: [] for row in data[1:]}
    for row in data[1:]:
        groups[row[1]].append(row[0])

    avg_mpgs = {}
    for origin, values in groups.items():
        avg_mpgs[origin] = mean(values)

    return avg_mpgs

if __name__ == "__main__":
    input_file = "mpg_agg_input.csv"
    output_file = "mpg_by_origin.csv"

    header, data = read_csv(input_file)
    avg_mpgs_by_origin = calculate_avg_mpg_by_origin(data)

    columns = ['origin', 'mpg']
    output_data = [['origin', 'mpg']] + \
                  [(k, v) for k, v in sorted(avg_mpgs_by_origin.items())]

    write_csv(output_file, columns, output_data)