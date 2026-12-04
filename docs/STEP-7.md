# SC07 Step 7 — Milestone Record & Feedback Action List

## Project and environment

- **Project:** SC07 · Smart Irrigation System (Soft Computing, Galgotias University)
- **Approved Team Roster:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Branch:** `step-7-final-documentation`
- **Python version:** `3.14.5` (project `.venv`; Streamlit `1.67.0`, scikit-learn `1.9.1`, pandas `3.0.6`)

## Review feedback action list

| Check or Gap | Action Taken and Evidence | Status |
| :--- | :--- | :--- |
| **Step 4: Minority class masking** | Added explicit class-level test metrics (Precision, Recall, F1) for Low, Medium, and minority High classes in `docs/STEP-4.md` and `data/reports/step4_baseline_metrics.csv`. | Done |
| **Step 5: Roster & advisory limits** | Reconciled the 5-member roster across all docs and clarified that outputs are qualitative decision-support priorities (not measured valve durations) in `docs/STEP-5.md` and `app.py`. | Done |
| **Step 6: Multi-class UI exports & recovery logs** | Generated multi-class independent UI comparison CSV (`data/reports/step6_multi_ui_reference_comparison.csv`) and missing-model recovery log (`data/reports/step6_missing_model_recovery_log.txt`). | Done |
| **Reproducibility & Fresh checks** | Verified unit tests (`test_irrigation_predict.py`) and baseline comparison (`src/compare_baseline.py`) pass cleanly in project environment. | Done |
| **Final Documentation & README** | Created comprehensive capstone report (`report/final_report.md`) and updated quick-start instructions in `README.md`. | Done |

## Rehearsal & Verification Results

| Test Case | Action / Input | Expected Behaviour | Observed Behaviour | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Normal** | Loaded validation sample #1 (`Low` need) | Displays recommendation card, metrics, and CSV download | Displayed `LOW IRRIGATION NEED` card with telemetry and CSV export | Pass |
| **Boundary** | Set `Soil_pH` to `0.0` and `14.0` | Accepts exact boundary values cleanly | Parsed successfully without errors in unit tests (`unittest`) | Pass |
| **Invalid** | Set `Soil_pH` = `15.0` or blank moisture | Rejects with field-specific `ValueError` banner | Displayed field-specific error banner and withheld prediction | Pass |
| **Missing Model** | Temporarily removed `models/ann_smart_irrigation.pkl` | Catches `FileNotFoundError`, displays error banner, and halts via `st.stop()` | Verified in `data/reports/step6_missing_model_recovery_log.txt` | Pass |
| **Multi-Class Parity** | Compared independent UI exports across `Low`, `Medium`, `High` | 100% parity between UI and backend reference | Verified in `data/reports/step6_multi_ui_reference_comparison.csv` | Pass |

## Team Contributions

- **Raj Ali (Team Lead & Primary Developer):** System architecture, data pipeline (`prepare_data.py`), baseline comparison (`src/compare_baseline.py`), inference engine (`src/predict_irrigation.py`), Streamlit application (`app.py`), evidence generation, and Git branch management.
- **Sahitya:** Cross-checked row counts, verified input boundaries, and audited validation/test metric consistency.
- **Swati:** Defined soil/weather parameter schemas, agronomic threshold rules, and documentation reviews.
- **Nisha:** Conducted QA verification, error analysis reviews, and test log audits.
- **Aditya Kumar:** Assisted with UI wireframe review, report formatting checks, and portal submission validation.
