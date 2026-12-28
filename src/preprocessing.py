"""Text preprocessing helpers for scam-message classification."""

import re
from functools import lru_cache

import nltk
from nltk.corpus import stopwords


@lru_cache(maxsize=1)
def _english_stop_words() -> set[str]:
    """Load English stopwords, downloading the NLTK corpus only when needed."""
    try:
        return set(stopwords.words("english"))
    except LookupError:
        nltk.download("stopwords", quiet=True)
        return set(stopwords.words("english"))


def clean_text(text: str) -> str:
    """Normalize a message while retaining words and numbers."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    normalized = re.sub(r"[^a-zA-Z0-9\\s]", " ", text.lower())
    words = normalized.split()
    stop_words = _english_stop_words()
    return " ".join(word for word in words if word not in stop_words)
