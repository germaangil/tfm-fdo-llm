import csv
import numpy as np

def minmax_scale(data, feature):
    min_val = np.min(data[:, feature])
    max_val = np.max(data[:, feature])
    return (data[:, feature] - min_val) / (max_val - min_val)

def main():
    input_file = "diabetes_input.csv"
    output_file = "diabetes_norm.csv"

    input_data = []
    with open(input_file, "r") as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            input_data.append(list(map(float, row)))

    data = np.array(input_data)
    data = np.delete(data, -1, axis=1)  # Remove the target column
    min_max_scaled_data = np.hstack((data, minmax_scale(data, -1)))  # Add the min-max scaled target column

    output_data = [input_data[0]] + [row + [min_max_scaled_data[-1]] for row in min_max_scaled_data]

    columns = input_data[0] + ['target', 'target_minmax']
    with open(output_file, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(output_data)

if __name__ == "__main__":
    main()