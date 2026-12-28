"""Train and evaluate the scam-message classifier.

Run from any working directory with:
    python -m src.train_model
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "spam.csv"
MODEL_PATH = ROOT / "models" / "model.pkl"


def load_dataset() -> pd.DataFrame:
    """Load the SMS Spam Collection CSV (v1 label, v2 message)."""
    if not DATA_PATH.is_file():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    frame = pd.read_csv(DATA_PATH, encoding="latin-1")
    if {"v1", "v2"}.issubset(frame.columns):
        frame = frame.rename(columns={"v1": "label", "v2": "message"})
    elif not {"label", "message"}.issubset(frame.columns):
        raise ValueError(
            "Expected dataset columns 'v1'/'v2' or 'label'/'message'. "
            f"Found: {list(frame.columns)}"
        )

    frame = frame[["label", "message"]].dropna()
    frame["label"] = frame["label"].astype(str).str.strip().str.lower()
    frame["message"] = frame["message"].astype(str)
    frame = frame[frame["label"].isin(["spam", "ham"])]
    if frame.empty:
        raise ValueError("Dataset contains no valid ham/spam rows.")
    return frame


def build_model() -> Pipeline:
    """Build a single pipeline used consistently for training and inference."""
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(lowercase=True, ngram_range=(1, 2))),
            ("classifier", MultinomialNB()),
        ]
    )


def train() -> Pipeline:
    frame = load_dataset()
    X_train, X_test, y_train, y_test = train_test_split(
        frame["message"],
        frame["label"],
        test_size=0.2,
        random_state=42,
        stratify=frame["label"],
    )

    model = build_model()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    print(f"Dataset rows: {len(frame)}")
    print(f"Training rows: {len(X_train)} | Test rows: {len(X_test)}")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print(classification_report(y_test, predictions, zero_division=0))

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model to: {MODEL_PATH}")
    return model


if __name__ == "__main__":
    train()
