import os
import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB


# --------------------------
# Load Dataset
# --------------------------

train = pd.read_csv(
    "ml/datasets/train.txt",
    sep=";",
    names=["text", "emotion"]
)

val = pd.read_csv(
    "ml/datasets/val.txt",
    sep=";",
    names=["text", "emotion"]
)

X_train = train["text"]
y_train = train["emotion"]

X_val = val["text"]
y_val = val["emotion"]


# --------------------------
# Models
# --------------------------

models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Linear SVM": LinearSVC()
}

best_model = None
best_accuracy = 0
best_name = ""


# --------------------------
# Train Models
# --------------------------

for name, model in models.items():

    print("=" * 60)
    print(name)
    print("=" * 60)

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_val)

    accuracy = accuracy_score(y_val, predictions)

    print(f"Accuracy: {accuracy:.4f}")

    print(classification_report(y_val, predictions))

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = pipeline
        best_name = name


# --------------------------
# Save Best Model
# --------------------------

os.makedirs("ml/saved_models", exist_ok=True)

joblib.dump(
    best_model,
    "ml/saved_models/emotion_model.pkl"
)

print("\n")
print("=" * 60)
print("BEST MODEL")
print("=" * 60)
print(best_name)
print(f"Accuracy: {best_accuracy:.4f}")
print("Saved to ml/saved_models/emotion_model.pkl")