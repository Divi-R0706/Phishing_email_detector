# Phishing Email Detection

A Flask web application that classifies email text as phishing or legitimate using a saved machine learning model and vectorizer.

## Features

- Paste email content into a browser form
- Predict whether the email is phishing or legitimate
- Uses saved `phishing_model.pkl` and `vectorizer.pkl` files
- Runs locally with Flask
- Clean responsive user interface

## Project Structure

```text
phishing_email_detection/
├── app.py
├── requirements.txt
├── phishing_model.pkl
├── vectorizer.pkl
├── README.md
└── templates/
    └── index.html
```

## Requirements

- Python 3.12 or newer
- pip
- Virtual environment recommended

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/phishing_email_detection.git
cd phishing_email_detection
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

Start the Flask server:

```bash
python app.py
```

Open the app in your browser:

```text
http://127.0.0.1:8080
```

## How It Works

1. The user enters email text in the web form.
2. The saved vectorizer converts the text into numerical features.
3. The trained model predicts whether the email is phishing or legitimate.
4. The result is displayed on the webpage.

## Model Files

This project requires these files in the project root:

```text
phishing_model.pkl
vectorizer.pkl
```

Do not remove or rename these files unless you also update the paths in `app.py`.

## Notes

- The model and vectorizer are loaded with `joblib.load()`.
- If model loading fails, make sure the `.pkl` files are valid and were saved using a compatible Python/scikit-learn version.
- This app checks text only. It does not scan links, attachments, or email headers.

## Tech Stack

- Python
- Flask
- scikit-learn
- joblib
- HTML/CSS

