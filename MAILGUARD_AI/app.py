from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from pathlib import Path
from datetime import datetime
import csv

from config import Config
from services.scanner import scan_email
from services.dataset_service import dataset_summary

app = Flask(__name__)
app.config.from_object(Config)
Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
Path("models").mkdir(exist_ok=True)

@app.route("/")
def dashboard():
    summary = dataset_summary()
    return render_template("dashboard.html", summary=summary)

@app.route("/scan")
def scanner():
    return render_template("scanner.html")

@app.route("/api/scan", methods=["POST"])
def api_scan():
    data = request.get_json(silent=True) or request.form
    email_text = (data.get("email_text") or "").strip()
    if len(email_text) < 5:
        return jsonify({"error": "Please enter an email message containing at least 5 characters."}), 400
    if len(email_text) > 20000:
        return jsonify({"error": "Email is too long. Please keep it under 20,000 characters."}), 400
    result = scan_email(email_text)
    Path("data").mkdir(exist_ok=True)
    history_file = Path("data/scan_history.csv")
    new_file = not history_file.exists()
    with history_file.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "label", "score", "preview"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), result["label"],
                         result["threat_score"], email_text[:160].replace("\n", " ")])
    return jsonify(result)

@app.route("/datasets", methods=["GET", "POST"])
def datasets():
    if request.method == "POST":
        uploaded = request.files.get("dataset")
        if not uploaded or not uploaded.filename.lower().endswith(".csv"):
            flash("Please choose a CSV file.", "error")
        else:
            destination = Path(app.config["UPLOAD_FOLDER"]) / "emails.csv"
            uploaded.save(destination)
            flash("Dataset uploaded. Check that it has 'text' and 'label' columns.", "success")
        return redirect(url_for("datasets"))
    return render_template("datasets.html", summary=dataset_summary())

@app.route("/analytics")
def analytics():
    history_path = Path("data/scan_history.csv")
    rows = []
    if history_path.exists():
        with history_path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
    spam_count = sum(1 for r in rows if r.get("label") == "Spam")
    safe_count = len(rows) - spam_count
    return render_template("analytics.html", total=len(rows), spam=spam_count, safe=safe_count)

@app.route("/history")
def history():
    history_path = Path("data/scan_history.csv")
    rows = []
    if history_path.exists():
        with history_path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        rows.reverse()
    return render_template("history.html", rows=rows[:100])

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

if __name__ == "__main__":
    app.run(debug=True)
