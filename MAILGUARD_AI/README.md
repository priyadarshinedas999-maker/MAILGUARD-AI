# MAILGUARD AI

A Flask + HTML/CSS/JavaScript email spam detection academic prototype.

## 1. Open the project
Open this folder in VS Code. Open Terminal > New Terminal.

## 2. Activate the virtual environment (Windows PowerShell)
If your venv already exists:
```powershell
.\venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 3. Install packages
```powershell
python -m pip install -r requirements.txt
```

## 4. Start the website
```powershell
python app.py
```
Open http://127.0.0.1:5000 in your browser. Keep the terminal running.

## 5. Train the ML model
Prepare a CSV file with exactly these headers:
```csv
text,label
"Congratulations, you won a free prize. Click here.",spam
"Hi, our meeting is scheduled for 10 AM tomorrow.",ham
```
Upload the CSV from the Datasets page. Then run:
```powershell
python ml/train_model.py
```
Restart Flask if necessary. The scanner will use `models/spam_model.joblib` if it exists.

## Important
- The bundled scanner works in demo keyword mode until you train a model.
- The included sample CSV is not a scientifically valid training dataset; use a larger, representative, licensed dataset for evaluation.
- Threat score is a prototype estimate, not a calibrated probability.
- Do not upload confidential emails or deploy this development server publicly.
