
# Step 6 - Testing and validation

## Project and environment

- **Project:** SC07 · Smart Irrigation System (Soft Computing, Galgotias University)
- **Approved Team Roster:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Branch:** `main`
- **Commit tested:** `ce116a5`
- **Python version:** `3.14.5` (project `.venv`; Streamlit `1.67.0`, scikit-learn `1.9.1`, pandas `3.0.6`)
- **Launch from repository root:** `python -m streamlit run app.py`
- **Reference inputs:** Independent validation records across `Low`, `Medium`, and `High` classes from `data/processed/validation.csv`

## Planned tests and results

| ID | Input or action | Expected behaviour | Actual result | Status |
| :--- | :--- | :--- | :--- | :---: |
| T01 | Load Validation Sample #1 and run prediction | Display predicted class, recommendation text, telemetry metrics, and CSV download option | Displayed `LOW IRRIGATION NEED`, recommendation text, metrics, and downloaded `sc07_irrigation_prediction.csv` | PASS |
| T02 | Reload sample and set `Soil_pH` to `0.0` | Accept lower boundary limit and return a prediction | Accepted `Soil_pH = 0.0` and returned a prediction | PASS |
| T03 | Reload sample and set `Soil_pH` to `14.0` | Accept upper boundary limit and return a prediction | Accepted `Soil_pH = 14.0` and returned a prediction | PASS |
| T04 | Reload sample and set `Soil_pH` to `15.0` | Show pH range error and withhold prediction | Displayed `Input Validation Error: Soil_pH: use a value between 0 and 14.` and withheld prediction | PASS |
| T05 | Reload sample and enter `abc` in `Soil_pH` | Ask for a numeric value and withhold prediction | Displayed `Input Validation Error: Soil_pH: enter a number.` and withheld prediction | PASS |
| T06 | Reload sample and leave `Soil_Moisture` blank | Name the missing field and withhold prediction | Displayed `Input Validation Error: Soil_Moisture: enter a value.` and withheld prediction | PASS |
| T07 | Temporarily move `models/ann_smart_irrigation.pkl` and test model loader | Explain missing saved model and stop before rendering the form | Caught `FileNotFoundError`, displayed `Failed to load saved ANN model` error banner, and halted execution via `st.stop()`; log saved in `data/reports/step6_missing_model_recovery_log.txt` | PASS |
| T08 | Restore `models/ann_smart_irrigation.pkl` and re-run inference | Recover form and return prediction for the normal sample | Model reloaded cleanly and returned `Low` prediction; log saved in `data/reports/step6_missing_model_recovery_log.txt` | PASS |
| T09 | Run multi-row UI vs reference inference comparison across `Low`, `Medium`, and `High` samples | All 19 inputs and predicted classes match between independent UI exports and backend inference | Verified 100% parity across Row #0 (`Low`), Row #3 (`Medium`), and Row #57 (`High` -> `Medium`) in `data/reports/step6_multi_ui_reference_comparison.csv` | PASS |
| T10 | Run `python -m unittest -v test_irrigation_predict` | All 5 input validation unit tests run and finish with `OK` | All 5 tests showed `ok`; terminal reported `Ran 5 tests in 0.000s` and `OK` | PASS |

## Evidence

| Test ID | File path or exact observed output |
| :--- | :--- |
| T01 | Browser download saved as `data/reports/step6_ui_prediction.csv` |
| T02–T03 | Boundary values `Soil_pH = 0.0` and `14.0` accepted by `validate_inputs()` and UI |
| T04–T06 | UI displayed field-specific `Input Validation Error` banners and withheld prediction |
| T07–T08 | Reproducible missing-model & restored-model log saved at `data/reports/step6_missing_model_recovery_log.txt` via `generate_step6_evidence.py` |
| T09 | Single-row check (`src/compare_step6_predictions.py`) + multi-class independent comparison saved at `data/reports/step6_multi_ui_reference_comparison.csv` |
| T10 | `test_irrigation_predict.py`: 5/5 tests passed (`Ran 5 tests in 0.000s — OK`) |

### Multi-Class UI vs Backend Reference Comparison (`data/reports/step6_multi_ui_reference_comparison.csv`)

| Validation Row | True Label | UI Export Prediction | Backend Reference Prediction | Soil Moisture (%) | Rainfall (mm) | Crop Type | UI Matches Backend |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | Low | Low | Low | 50.18 | 1778.40 | Maize | True |
| 3 | Medium | Medium | Medium | 52.51 | 113.17 | Rice | True |
| 57 | High | Medium | Medium | 20.65 | 323.54 | Cotton | True |

### Missing-Model & Restored-Model Reproducible Run Log (`data/reports/step6_missing_model_recovery_log.txt`)

[STEP 1 - MISSING MODEL] Temporarily moved models/ann_smart_irrigation.pkl
[PASS - T07] Caught expected FileNotFoundError: Required model artifact not found at /Users/rajali/Desktop/Smart irrigation system/models/ann_smart_irrigation.pkl
[STEP 2 - RESTORED MODEL] Restored models/ann_smart_irrigation.pkl
[PASS - T08] Recovered model inference succeeded -> Predicted Class: Low

## Failures, fixes and retests

| Test ID | What failed | What changed and where | Result of repeating the case and a normal case |
| :--- | :--- | :--- | :--- |
| T09 | Initial comparison covered only a single validation record (`Row #0`) | Added `generate_step6_evidence.py` to test and export independent validation samples spanning `Low`, `Medium`, and `High` classes into `data/reports/step6_multi_ui_reference_comparison.csv` | Verified 100% UI-to-backend input and prediction parity across all three irrigation categories |
| T07–T08 | Missing-model recovery lacked a saved reproducible run log | Added automated rename/restore verification in `generate_step6_evidence.py` and persisted terminal output to `data/reports/step6_missing_model_recovery_log.txt` | Confirmed clean `FileNotFoundError` interception and full post-restoration inference recovery |

## Known limits

- Automated unit tests cover input validation rules; end-to-end UI rendering was verified manually in the browser on macOS.

- Displayed irrigation categories (`Low`, `Medium`, `High`) are qualitative decision-support priorities, not calibrated valve-duration commands (minutes) or volumetric water prescriptions (litres).

- SC07 is an educational Soft Computing prototype (held-out test accuracy: `71.27%`) and does not replace physical soil-moisture sensors or agronomist advice.

## Contributions

- **Raj Ali (Team Lead & Primary Developer):** Authored `src/compare_step6_predictions.py` and `generate_step6_evidence.py`, executed T01–T10 test cases, generated multi-class UI comparison CSVs and missing-model recovery run logs, verified automated unit tests (`test_irrigation_predict.py`), and documented `docs/STEP-6.md`.

- **Sahitya:** Assisted with boundary value verification and UI error message checks.

- **Swati:** Assisted with agronomic constraint review and known-limits documentation.

- **Nisha:** Assisted with test execution log verification and Markdown table review.

- **Aditya Kumar:** Assisted with final report preview and portal submission checklist.
