import pandas as pd

columns = [
    "target",
    "id",
    "date",
    "flag",
    "user",
    "text"
]

df = pd.read_csv(
    "ml/datasets/training.1600000.processed.noemoticon.csv",
    encoding="latin-1",
    names=columns
)

print("=" * 60)
print(df.head())

print("\n")

print(df.info())

print("\n")

print(df["target"].value_counts())