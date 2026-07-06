import pandas as pd
import numpy as np

titanic_vc = pd.read_csv("titanic_vc_input.csv")
titanic_class_counts = titanic_vc.value_counts(normalize=True).to_csv("titanic_class_counts.csv", index=False)