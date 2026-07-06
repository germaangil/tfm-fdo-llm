import csv
from collections import defaultdict

# Read the input file
input_file = 'tips_agg_input.csv'
output_file = 'tips_by_day.csv'

input_data = []
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header line
    for row in reader:
        input_data.append(row)

# Process the data
data_by_day = defaultdict(lambda: [0.0, 0])  # [total_tips, count]
for row in input_data:
    day, tip = row[4], float(row[5])
    data_by_day[day][0] += tip
    data_by_day[day][1] += 1

# Write the output file
output_data = [['day', 'tip']]
for day, (total_tips, count) in data_by_day.items():
    avg_tip = total_tips / count
    output_data.append([day, avg_tip])

with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_data)