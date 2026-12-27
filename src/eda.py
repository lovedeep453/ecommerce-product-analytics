import pandas as pd

df = pd.read_csv("data/raw/2019-Oct.csv", nrows=100000)

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values (%):")
print(df.isnull().mean() * 100)

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nEvent types:")
print(df["event_type"].value_counts())

print("\nNumerical summary:")
print(df.describe())