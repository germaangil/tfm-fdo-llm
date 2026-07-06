import pandas as pd

# Read the input CSV file
input_df = pd.read_csv('titanic_rate_input.csv', header=None, names=['sex', 'survived'])

# Perform the transformation: count the number of survivors for each sex
survived_counts = input_df.groupby('sex')['survived'].sum()

# Calculate the survival rate for each sex
survival_rates = survived_counts.apply(lambda x: x / len(input_df))

# Write the output CSV file
output_df = pd.DataFrame(data=survival_rates.to_dict(list_values=True), columns=['sex', 'survived'])
output_df.to_csv('titanic_surv_by_sex.csv', index=False)