import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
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

# Keep only required columns
df = df[["text", "target"]]

# Convert labels
label_map = {
    0: "negative",
    4: "positive"
}

df["target"] = df["target"].map(label_map)

print(df.head())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["target"],
    test_size=0.2,
    random_state=42,
    stratify=df["target"]
)

# Build pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=5000)),
    ("classifier", LogisticRegression(max_iter=1000))
])

print("Training model...")
model.fit(X_train, y_train)

# Evaluate
pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, pred))
print("\nClassification Report:")
print(classification_report(y_test, pred))

# Save model
joblib.dump(model, "ml/sentiment/saved_models/sentiment_model.pkl")

print("\nModel saved successfully!")
