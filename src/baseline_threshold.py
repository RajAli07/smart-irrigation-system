import sys
from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

PROJECT_ROOT = Path(__file__).resolve().parents[1]
VAL_FILE = PROJECT_ROOT / "data" / "processed" / "validation.csv"
REPORT_FILE = PROJECT_ROOT / "data" / "reports" / "step1_baseline_validation.md"
TARGET_COL = "Irrigation_Need"
LABELS = ["Low", "Medium", "High"]


def predict_threshold(row: pd.Series) -> str:
    moisture = row["Soil_Moisture"]
    rainfall = row["Rainfall_mm"]

    if moisture < 20.0 and rainfall < 500.0:
        return "High"
    if moisture >= 40.0 or rainfall >= 1200.0:
        return "Low"
    return "Medium"


def run_baseline():
    if not VAL_FILE.exists():
        print(f"[ERROR] Validation file not found: {VAL_FILE}")
        sys.exit(1)

    df = pd.read_csv(VAL_FILE)
    y_true = df[TARGET_COL]
    y_pred = df.apply(predict_threshold, axis=1)

    acc = accuracy_score(y_true, y_pred)
    clf_report = classification_report(y_true, y_pred, labels=LABELS, zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=LABELS)

    cm_df = pd.DataFrame(
        cm,
        index=[f"Actual_{l}" for l in LABELS],
        columns=[f"Pred_{l}" for l in LABELS],
    )

    fence = "```"
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    report_md = (
        f"# SC07 Step 1 — Threshold Baseline Validation Results\n\n"
        f"**Evaluation Dataset:** `data/processed/validation.csv` ({len(df):,} records)\n"
        f"**Baseline Rule:**\n"
        f"- **High:** `Soil_Moisture < 20%` AND `Rainfall_mm < 500 mm`\n"
        f"- **Low:** `Soil_Moisture >= 40%` OR `Rainfall_mm >= 1200 mm`\n"
        f"- **Medium:** All other cases\n\n"
        f"## Overall Accuracy\n"
        f"- **Validation Accuracy:** `{acc:.4f}` ({acc * 100:.2f}%)\n\n"
        f"## Classification Report\n"
        f"{fence}text\n{clf_report.strip()}\n{fence}\n\n"
        f"## Confusion Matrix\n"
        f"{fence}text\n{cm_df.to_string()}\n{fence}\n\n"
        f"## Takeaway\n"
        f"This simple two-feature rule-based baseline establishes a clear benchmark for Step 1 "
        f"and demonstrates why multi-feature learning (Step 3 ANN model) is required to capture "
        f"complex soil, crop, and weather interactions.\n"
    )

    REPORT_FILE.write_text(report_md, encoding="utf-8")
    print(f"[SUCCESS] Baseline Accuracy: {acc * 100:.2f}%")
    print(f"[SUCCESS] Validation report saved to: {REPORT_FILE.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    run_baseline()