import pandas as pd

# Read the input CSV file
df = pd.read_csv("gapminder_input.csv")

# Transform the data and write to the output CSV file
df["log_pop"] = np.log(df["pop"])
df.to_csv("gapminder_logpop.csv", index=False)