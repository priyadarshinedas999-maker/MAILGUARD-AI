from pathlib import Path
import csv

DATASET = Path("data/uploads/emails.csv")

def dataset_summary():
    if not DATASET.exists():
        return {"exists": False, "rows": 0, "spam": 0, "ham": 0, "filename": "No dataset uploaded"}
    rows = spam = ham = 0
    try:
        with DATASET.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows += 1
                label = str(row.get("label", "")).strip().lower()
                if label == "spam":
                    spam += 1
                elif label in ("ham", "not spam", "0", "legitimate"):
                    ham += 1
        return {"exists": True, "rows": rows, "spam": spam, "ham": ham, "filename": DATASET.name}
    except Exception:
        return {"exists": True, "rows": 0, "spam": 0, "ham": 0, "filename": "Could not read CSV"}
