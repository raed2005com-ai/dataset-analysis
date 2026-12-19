import pandas as pd

df = pd.read_csv("data/titanic3.csv")

print("Shape (rows, cols):", df.shape)
print("\nMissing values per column:")
print(df.isna().sum()[df.isna().sum() > 0])

print("\nNumeric summary:")
print(df.describe())
