"""Prediction helpers for the trained scam-message classifier."""

from pathlib import Path
from functools import lru_cache

import joblib

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model.pkl"


@lru_cache(maxsize=1)
def _load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model not found at {MODEL_PATH}. Train it with "
            "'python -m src.train_model' first."
        )
    return joblib.load(MODEL_PATH)


def predict_message(text: str) -> str:
    """Return 'Scam' or 'Safe' for a non-empty message."""
    if not isinstance(text, str):
        raise TypeError("message must be a string")
    if not text.strip():
        raise ValueError("message must not be empty")

    prediction = str(_load_model().predict([text])[0]).strip().lower()
    if prediction == "spam":
        return "Scam"
    if prediction == "ham":
        return "Safe"
    raise ValueError(f"Unexpected model label: {prediction!r}")


if __name__ == "__main__":
    sample = input("Enter a message to check: ").strip()
    if sample:
        print(f"Prediction: {predict_message(sample)}")
    else:
        print("Please enter a non-empty message.")
