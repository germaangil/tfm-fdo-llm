import csv
from statistics import mean

def calculate_rolling_mean(data, window_size):
    rolling_mean = []
    for i in range(window_size, len(data)):
        rolling_mean.append(mean(data[i - window_size: i]))
    return rolling_mean

input_files = ['temp_rolling_input.csv']
output_file = 'temp_rolling_output.csv'
window_size = 7

# Read input files
data = []
columns = []
with open(input_files[0], 'r') as f:
    reader = csv.reader(f)
    header = next(reader)
    columns = header
    for row in reader:
        data.append(row)

# Calculate rolling mean
rolling_mean = calculate_rolling_mean([row[1] for row in data], window_size)

# Add rolling_mean_7 column to data
for i, row in enumerate(data):
    if i + 1 < len(data) and i >= window_size:
        row.append(rolling_mean[i - window_size + 1])
    else:
        row.append('')

# Write output file
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(columns + ['rolling_mean_7'])
    writer.writerows(data)