# Step 8 - Final demonstration and handover

## Project and checked version

- **Project:** SC07 · Smart Irrigation System (Soft Computing, Galgotias University)
- **Approved Team Roster:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Branch:** `step-8-final-demo` (created from `step-7-final-documentation`)
- **Tested code/documentation commit:** `a8c3195`
- **Python version:** `3.14.5` (project `.venv`)
- **Final check evidence:** `data/reports/step8_final_checks.txt`

## Final automated checks (Action 10)

- **Unit tests (`test_irrigation_predict.py`):** 5/5 tests passed (`OK`, exit code `0`).
- **Multi-class UI vs Backend reference parity:** Verified across `Low` (Row #0), `Medium` (Row #3), and `High` (Row #57 -> `Medium`) in `data/reports/step6_multi_ui_reference_comparison.csv` (`UI_Matches_Backend_Inference = True`).
- **Missing-model & restoration recovery:** Verified safe `FileNotFoundError` interception and clean post-restoration inference in `data/reports/step6_missing_model_recovery_log.txt`.

## Demonstration observations (Actions 11 & 13)

| Case | What was shown | Observed result |
| :--- | :--- | :--- |
| **Normal input** | Validation sample #1 (`Low` irrigation need) | Displayed `LOW IRRIGATION NEED` recommendation card, soil/weather telemetry metrics, educational notice, and CSV export (`sc07_irrigation_prediction.csv`) |
| **Upper pH boundary** | Same input with `Soil_pH` set to `14.0` | Accepted lower/upper boundary (`0.0`–`14.0`) cleanly and returned prediction |
| **Invalid pH input** | Same input with `Soil_pH` set to `15.0` | Rejected out-of-range value with field-specific `Input Validation Error` banner and withheld prediction |
| **Baseline comparison** | Held-out test split (1,500 rows) | Demonstrated Step 3 ANN (`71.27%` accuracy) vs domain threshold baseline (`59.87%` accuracy) using `results/step4_baseline_vs_ann.png` |
| **Missing model guard** | Model artifact temporarily absent | Safely halted UI rendering via `st.stop()` with clear error banner; recovered immediately upon restoration |

## Contributions and explanation (Action 12)

Every team member understands the end-to-end Soft Computing workflow and is prepared to explain their completed module, design decisions, and system limitations:

- **Raj Ali (Team Lead & Primary Developer):**
  - *Completed work:* End-to-end pipeline architecture, stratified data preparation (`prepare_data.py`), ANN classifier training (`MLPClassifier(16, 8)`), baseline comparison (`src/compare_baseline.py`), Streamlit interface (`app.py`), automated evidence scripts (`generate_step6_evidence.py`), and Git branch management.
  - *Design decision & limit:* Selected a compact `(16, 8)` MLP architecture to prevent overfitting on tabular features while acknowledging minority class (`High`, 3.4% support) recall limitations.
- **Sahitya:**
  - *Completed work:* Dataset split verification, boundary value testing (`Soil_pH` `0.0`–`14.0`), and validation/test metric auditing (`docs/STEP-4.md`).
  - *Design decision & limit:* Enforced strict numeric bounds in `validate_inputs()` to prevent physically impossible sensor readings from reaching the model.
- **Swati:**
  - *Completed work:* Agronomic feature schema mapping (19 soil, weather, and crop features), threshold baseline rule design, and qualitative advisory limit documentation (`docs/STEP-5.md`).
  - *Design decision & limit:* Framed model outputs as qualitative priority tiers (`Low`, `Medium`, `High`) rather than exact valve-duration commands (minutes/litres) since hydraulic flow rates are not modeled.
- **Nisha:**
  - *Completed work:* Quality assurance testing, class-level confusion/error analysis, unit test log audits (`docs/STEP-6.md`), and milestone documentation review.
  - *Design decision & limit:* Verified UI-to-backend CSV parity across all three output classes to ensure zero serialization drift between the web app and Python script.
- **Aditya Kumar:**
  - *Completed work:* UI layout and dark-theme usability checks (`.streamlit/config.toml`), final report formatting (`report/final_report.md`), and portal submission verification (`docs/STEP-7.md`, `docs/STEP-8.md`).
  - *Design decision & limit:* Structured clear user-facing error banners and educational disclaimers so non-technical users understand prototype boundaries.

## Known limits and handover status

- **Qualitative Advisory Scope:** Outputs indicate decision-support irrigation priority, not calibrated hardware valve timings.
- **Class Imbalance:** Extreme rarity of `High` irrigation records (3.4% of dataset) limits minority recall compared to `Low` and `Medium` classes.
- **Handover Status:** Code, saved model (`models/ann_smart_irrigation.pkl`), evaluation charts, and milestone records (`STEP-1.md` through `STEP-8.md`) are published on `step-8-final-demo`.
