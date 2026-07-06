import pandas as pd

# Read the input data
df = pd.read_csv("titanic_rate_input.csv")

# Calculate the survival rate for each sex
survival_rate = df.groupby('sex')['survived'].mean()

# Write the output data
df = pd.DataFrame({'sex': survival_rate.index, 'survived': survival_rate.values})
df.to_csv("titanic_surv_by_sex.csv", index=False)