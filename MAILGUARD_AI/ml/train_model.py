"""Train a baseline text classifier from data/uploads/emails.csv.

CSV must contain two columns:
    text,label
Labels should be 'spam' and 'ham' (or 'not spam').
Run from the project root: python ml/train_model.py
"""
from pathlib import Path
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

DATA_PATH = Path("data/uploads/emails.csv")
MODEL_PATH = Path("models/spam_model.joblib")

if not DATA_PATH.exists():
    raise SystemExit("Dataset not found. Upload data/uploads/emails.csv first.")

df = pd.read_csv(DATA_PATH)
if not {"text", "label"}.issubset(df.columns):
    raise SystemExit("CSV must contain columns named: text,label")

df = df[["text", "label"]].dropna()
df["text"] = df["text"].astype(str)
df["label"] = df["label"].astype(str).str.strip().str.lower()
df["label"] = df["label"].replace({"not spam": "ham", "legitimate": "ham", "0": "ham", "1": "spam"})
df = df[df["label"].isin(["spam", "ham"])]

if len(df) < 10 or df["label"].nunique() < 2:
    raise SystemExit("Please provide at least 10 labelled rows and both spam and ham examples.")

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=30000)),
    ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
])

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
)
pipeline.fit(X_train, y_train)
predictions = pipeline.predict(X_test)
print(classification_report(y_test, predictions, zero_division=0))

MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(pipeline, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")
