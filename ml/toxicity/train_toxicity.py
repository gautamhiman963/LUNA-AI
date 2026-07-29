import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# -------------------------
# Load Dataset
# -------------------------

df = pd.read_csv("ml/datasets/train.csv")

# -------------------------
# Create Binary Label
# -------------------------

toxicity_columns = [
    "toxic",
    "severe_toxic",
    "obscene",
    "threat",
    "insult",
    "identity_hate"
]

df["label"] = (
    df[toxicity_columns].sum(axis=1) > 0
).astype(int)

# Keep only required columns
df = df[["comment_text", "label"]]

# Convert labels
df["label"] = df["label"].map({
    0: "non-toxic",
    1: "toxic"
})

print(df.head())

# -------------------------
# Split Dataset
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    df["comment_text"],
    df["label"],
    test_size=0.2,
    random_state=42,
    stratify=df["label"]
)

# -------------------------
# Build Pipeline
# -------------------------

model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=10000)),
    ("classifier", LogisticRegression(max_iter=1000))
])

print("\nTraining toxicity model...\n")

model.fit(X_train, y_train)

# -------------------------
# Evaluate
# -------------------------

pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, pred))

print("\nClassification Report:\n")
print(classification_report(y_test, pred))

# -------------------------
# Save Model
# -------------------------

os.makedirs(
    "ml/toxicity/saved_models",
    exist_ok=True
)

joblib.dump(
    model,
    "ml/toxicity/saved_models/toxicity_model.pkl"
)

print("\n✅ Model saved successfully!")