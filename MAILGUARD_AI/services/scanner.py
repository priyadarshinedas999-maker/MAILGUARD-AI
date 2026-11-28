from pathlib import Path
import joblib
import re

MODEL_PATH = Path("models/spam_model.joblib")

def _load_model():
    if MODEL_PATH.exists():
        try:
            return joblib.load(MODEL_PATH)
        except Exception:
            return None
    return None

def scan_email(text):
    """Uses the trained sklearn pipeline when available; otherwise uses a transparent demo heuristic."""
    model = _load_model()
    if model is not None:
        prediction = str(model.predict([text])[0]).strip().lower()
        try:
            probabilities = model.predict_proba([text])[0]
            classes = [str(c).strip().lower() for c in model.classes_]
            spam_index = classes.index("spam") if "spam" in classes else None
            score = int(round(float(probabilities[spam_index]) * 100)) if spam_index is not None else (85 if prediction == "spam" else 10)
        except Exception:
            score = 85 if prediction == "spam" else 10
        method = "Trained machine-learning model"
    else:
        suspicious = [
            "claim your prize", "winner", "free gift", "click here", "verify your account",
            "urgent", "limited time", "act now", "bank details", "password", "lottery",
            "cash prize", "you have won", "wire transfer", "congratulations"
        ]
        lowered = text.lower()
        hits = [phrase for phrase in suspicious if phrase in lowered]
        score = min(95, 8 + len(hits) * 17)
        prediction = "spam" if score >= 42 else "ham"
        method = "Demo keyword-based mode (train the ML model for real model predictions)"

    label = "Spam" if prediction in ("spam", "1", "true") else "Not Spam"
    score = max(1, min(99, score))
    keywords = ["winner", "free", "urgent", "click here", "verify", "password", "prize", "bank details"]
    found = [word for word in keywords if word in text.lower()]
    return {
        "label": label,
        "threat_score": score,
        "confidence": 100 - score if label == "Not Spam" else score,
        "method": method,
        "matched_terms": found,
        "details": [
            "Suspicious wording detected" if found else "No listed suspicious keywords found",
            "Review links and sender address before responding",
            "Never share passwords or banking credentials by email"
        ]
    }
