"""Streamlit interface for the scam-message classifier."""

from pathlib import Path
import sys

# Streamlit Cloud may execute this file with app/ as the import root.
# Add the repository root so the sibling src/ package is importable.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from src.predict import predict_message

st.set_page_config(page_title="Scam Threat Detector", page_icon="🛡️")
st.title("🛡️ AI-Powered Scam Threat Detector")
st.write(
    "Check a text message for common spam/scam patterns using a "
    "machine-learning classifier."
)

message = st.text_area(
    "Enter a message",
    placeholder="Paste the message you want to check...",
    height=160,
)

if st.button("Analyze message", type="primary"):
    if not message.strip():
        st.warning("Please enter a message before running the check.")
    else:
        try:
            result = predict_message(message)
            if result == "Scam":
                st.error("Potential scam/spam message detected.")
            else:
                st.success("The model classified this message as likely legitimate.")
            st.caption(
                "This is an automated prediction, not a guarantee. "
                "Do not click suspicious links or share sensitive information."
            )
        except (FileNotFoundError, ValueError, RuntimeError) as exc:
            st.error(str(exc))
