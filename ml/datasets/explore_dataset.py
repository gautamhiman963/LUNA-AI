import pandas as pd

# Read training dataset
df = pd.read_csv(
    "ml/datasets/train.txt",
    sep=";",
    names=["text", "emotion"]
)

print("=" * 50)
print("FIRST 10 ROWS")
print("=" * 50)

print(df.head(10))

print("\n")

print("=" * 50)
print("DATASET INFO")
print("=" * 50)

print(df.info())

print("\n")

print("=" * 50)
print("COLUMNS")
print("=" * 50)

print(df.columns)

print("\n")

print("=" * 50)
print("EMOTION COUNTS")
print("=" * 50)

print(df["emotion"].value_counts())

print("\n")

print("=" * 50)
print("MISSING VALUES")
print("=" * 50)

print(df.isnull().sum())