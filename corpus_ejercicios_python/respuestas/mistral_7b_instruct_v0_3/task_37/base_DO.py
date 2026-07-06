import pandas as pd

# Read the input files
input_files = ['titanic_rate_input.csv']
dataframes = [pd.read_csv(file, header=None) for file in input_files]

# Combine the dataframes
df = pd.concat(dataframes, ignore_index=True)

# Rename the columns
df.columns = ['sex', 'survived']

# Calculate the survival rate by sex
survival_rates = df.groupby('sex')['survived'].mean()

# Set the output file name
output_file = 'titanic_surv_by_sex.csv'

# Write the output dataframe to the file
survival_rates.to_csv(output_file, index_label=['sex'], header=['survived'])

# Print the output dataframe shape and columns
print(f"# File: {output_file}  (.csv, {len(str(survival_rates.shape))} bytes)")
print(f"shape=({len(survival_rates.index)}, 2), columns=['sex', 'survived']")
print(survival_rates.to_string(index=survival_rates.index))