import pandas as pd
print("Shape:", df.shape, "Dtypes:", df.dtypes.to_dict())


df = pd.read_csv("data/titanic3.csv")

print("Shape (rows, cols):", df.shape)
print("\nMissing values per column:")
print(df.isna().sum()[df.isna().sum() > 0])

print("\nNumeric summary:")
print(df.describe())
import numpy as np

# مثال على عمود age بعد إزالة القيم الناقصة للحسابات العددية
age_arr = df["age"].dropna().to_numpy()

print("\nNumPy age stats:")
print("mean:", np.mean(age_arr))
print("std (ddof=0):", np.std(age_arr))
print("max:", np.max(age_arr))
print("argmax index:", np.argmax(age_arr))

high_age_mask = age_arr > 50
age_labels = np.where(age_arr > 50, "Senior/Older", "Adult/Young")
print("count > 50:", high_age_mask.sum())

# Normalize using broadcasting: pandas uses sample std (ddof=1) by default,
# whereas numpy std uses population std (ddof=0) by default.
age_norm = (age_arr - age_arr.mean()) / age_arr.std()
print("normalized sample (first 5):", age_norm[:5])
print(df.groupby("pclass", dropna=False)["fare"].agg(["mean", "median"]).head())
