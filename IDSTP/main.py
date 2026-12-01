import pandas as pd

df = pd.read_csv("IDSTP\palmerpenguins_original (2).csv")

# Explore the data

# print(df.info())
print(df.describe(include="all"))

