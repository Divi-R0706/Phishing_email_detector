import pickle
from pathlib import Path

import joblib
from flask import Flask, render_template, request


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "phishing_model.pkl"
VECTORIZER_PATH = BASE_DIR / "vectorizer.pkl"

app = Flask(__name__)


def load_model_file(path):
    if not path.exists():
        raise FileNotFoundError(f"Required file is missing: {path.name}")

    try:
        return joblib.load(path)
    except Exception as joblib_error:
        try:
            with path.open("rb") as file:
                return pickle.load(file)
        except Exception as pickle_error:
            raise RuntimeError(
                f"Could not load {path.name}. The file may be corrupted or saved "
                "with an incompatible Python/sklearn version."
            ) from pickle_error


model = load_model_file(MODEL_PATH)
vectorizer = load_model_file(VECTORIZER_PATH)


def normalize_prediction(prediction):
    value = prediction[0] if hasattr(prediction, "__len__") else prediction
    text = str(value).strip().lower()

    if text in {"1", "phishing", "spam", "malicious", "fraud"}:
        return "Phishing Email", "danger"

    return "Legitimate Email", "safe"


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    email_text = ""

    if request.method == "POST":
        email_text = request.form.get("email_text", "").strip()

        if email_text:
            features = vectorizer.transform([email_text])
            prediction = model.predict(features)
            label, status = normalize_prediction(prediction)
            result = {"label": label, "status": status}
        else:
            result = {
                "label": "Please enter email text before checking.",
                "status": "warning",
            }

    return render_template("index.html", result=result, email_text=email_text)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
