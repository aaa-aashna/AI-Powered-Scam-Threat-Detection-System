# AI-Powered Scam Threat Detection System

A small machine-learning project that classifies SMS-style text messages as **spam** or **ham (legitimate)** using a TF-IDF and Multinomial Naive Bayes pipeline. A Streamlit interface makes it easy to try the classifier.

> **Important:** This is an educational baseline, not a production security product. A message classified as safe can still be malicious. Never treat the prediction as a guarantee or use it as the sole basis for a security decision.

## Features

- Text-message classification with a scikit-learn pipeline.
- TF-IDF feature extraction with unigram and bigram features.
- Multinomial Naive Bayes classifier.
- Stratified train/test split and printed evaluation metrics.
- Command-line prediction helper.
- Streamlit user interface.

## Repository layout

```text
.
├── app/
│   └── app.py
├── data/
│   └── spam.csv
├── models/
│   └── model.pkl
├── src/
│   ├── predict.py
│   ├── preprocessing.py
│   └── train_model.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- pip

## Setup

Clone the repository and enter its directory:

```bash
git clone https://github.com/aaa-aashna/AI-Powered-Scam-Threat-Detection-System.git
cd AI-Powered-Scam-Threat-Detection-System
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Train and evaluate

The training script reads the SMS Spam Collection-style CSV in `data/spam.csv`. It supports the original `v1` / `v2` column names and normalized `label` / `message` names.

```bash
python -m src.train_model
```

The script creates a stratified 80/20 train/test split, prints accuracy and a classification report, and saves the fitted pipeline to `models/model.pkl`.

## Run a prediction in the terminal

```bash
python -m src.predict
```

Enter a message when prompted. The prediction helper returns `Scam` or `Safe`.

## Run the web app

From the repository root:

```bash
streamlit run app/app.py
```

Paste a message into the text area and select **Analyze message**.

## Dataset

The checked-in `data/spam.csv` uses the familiar SMS spam dataset structure: `v1` contains the class label (`ham` or `spam`) and `v2` contains the message text. Review the dataset's original source and license/usage terms before redistributing it outside this repository.

## Evaluation and limitations

Evaluation metrics are calculated from a held-out split when training runs. No fixed accuracy or F1 score is claimed here because results depend on the data and installed library versions.

This baseline:
- detects patterns in SMS-like text and may not generalize to emails, URLs, other languages, or new scam campaigns;
- can produce false positives and false negatives;
- does not inspect URLs, attachments, sender reputation, or external threat intelligence;
- should not be used as the only safeguard against fraud.

## Security note

The model file is a serialized Python object. Only load model artifacts from sources you trust. For reproducible deployment, train the model from the checked-in source and dataset in a controlled environment.

## Contributing

Issues and pull requests are welcome. Please include reproduction steps and relevant test details when reporting a bug.

## License

No license is currently included. Until a license is added, this repository is publicly viewable but reuse and redistribution permissions are not explicitly granted. Add a license only after confirming the intended terms for both your code and the dataset.
