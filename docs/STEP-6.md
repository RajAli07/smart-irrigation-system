# Step 6 - Testing and validation

## Project and environment

- **Project:** SC07 · Smart Irrigation System (Soft Computing, Galgotias University)
- **Branch:** `step-6-testing`
- **Commit tested:** `a557c7d`
- **Python version:** `3.14.5` (project `.venv`; Streamlit `1.67.0`, scikit-learn `1.9.1`, pandas `3.0.6`)
- **Launch from repository root:** `python -m streamlit run app.py`
- **Reference input:** First data row in `data/processed/validation.csv`

## Planned tests and results

| ID | Input or action | Expected behaviour | Actual result | Status |
| :--- | :--- | :--- | :--- | :---: |
| T01 | Load Validation Sample #1 and run prediction | Display predicted class, recommendation text, telemetry metrics, and CSV download option | Displayed `LOW IRRIGATION NEED`, recommendation text, metrics, and downloaded `sc07_irrigation_prediction.csv` | PASS |
| T02 | Reload sample and set `Soil_pH` to `0.0` | Accept lower boundary limit and return a prediction | Accepted `Soil_pH = 0.0` and returned a prediction | PASS |
| T03 | Reload sample and set `Soil_pH` to `14.0` | Accept upper boundary limit and return a prediction | Accepted `Soil_pH = 14.0` and returned a prediction | PASS |
| T04 | Reload sample and set `Soil_pH` to `15.0` | Show pH range error and withhold prediction | Displayed `Input Validation Error: Soil_pH: use a value between 0 and 14.` and withheld prediction | PASS |
| T05 | Reload sample and enter `abc` in `Soil_pH` | Ask for a numeric value and withhold prediction | Displayed `Input Validation Error: Soil_pH: enter a number.` and withheld prediction | PASS |
| T06 | Reload sample and leave `Soil_Moisture` blank | Name the missing field and withhold prediction | Displayed `Input Validation Error: Soil_Moisture: enter a value.` and withheld prediction | PASS |
| T07 | Start a temporary copy with `models/ann_smart_irrigation.pkl` renamed | Explain missing saved model and stop before rendering the form | Displayed `Failed to load saved ANN model` error banner and halted execution via `st.stop()` | PASS |
| T08 | Restore model filename in the copy and relaunch | Recover form and return prediction for the normal sample | Form restored and returned `LOW IRRIGATION NEED` for Validation Sample #1 | PASS |
| T09 | Run `python src/compare_step6_predictions.py` | All 19 inputs, predicted class, and recommendation match between UI export and reference CSV | Script printed `PASS: All 19 inputs, the predicted class, and recommendation match.` (`Class: Low`) | PASS |
| T10 | Run `python -m unittest -v test_irrigation_predict` | All 5 input validation unit tests run and finish with `OK` | All 5 tests showed `ok`; terminal reported `Ran 5 tests in 0.000s` and `OK` | PASS |

## Evidence

| Test ID | File path or exact observed output |
| :--- | :--- |
| T01 | Browser download saved as `data/reports/step6_ui_prediction.csv` |
| T02–T03 | Boundary values `Soil_pH = 0.0` and `14.0` accepted by `validate_inputs()` and UI |
| T04–T06 | UI displayed field-specific `Input Validation Error` banners and withheld prediction |
| T07–T08 | Missing-model guard (`FileNotFoundError` + `st.stop()`) triggered cleanly; normal inference recovered upon restore |
| T09 | `src/compare_step6_predictions.py` compared `data/reports/step6_ui_prediction.csv` against `data/reports/step5_ui_reference_prediction.csv` and printed `PASS` |
| T10 | `test_irrigation_predict.py`: 5/5 tests passed (`Ran 5 tests in 0.000s — OK`) |

## Failures, fixes and retests

| Test ID | What failed | What changed and where | Result of repeating the case and a normal case |
| :--- | :--- | :--- | :--- |
| T09 | Initial comparison script did not exist for SC07's mixed numeric and categorical schema | Created `src/compare_step6_predictions.py` using `NUMERIC_FEATURES` tolerance checks and exact string matching for categoricals and labels | Re-ran comparison script; printed `PASS` with all 19 inputs and `Low` class matching |
| T07–T08 | Intentional missing-model test in isolated copy | Restored `models/ann_smart_irrigation.pkl` and relaunched | Normal sample predicted `Low` cleanly |

No runtime crashes or unhandled defects were observed in the tested cases.

## Known limits

- The CSV comparison verifies UI-to-backend parity on the first validation record (`data/processed/validation.csv`).
- Automated unit tests cover input validation rules; end-to-end UI rendering was verified manually in the browser on macOS.
- SC07 is an educational Soft Computing prototype (held-out test accuracy: `71.27%`) and does not replace physical soil-moisture sensors or agronomist advice.

## Contributions

- **Raj Ali (Team Lead & Primary Developer):** Created `step-6-testing` branch, authored `src/compare_step6_predictions.py`, executed T01–T10 test cases, verified automated unit tests (`test_irrigation_predict.py`), and documented `docs/STEP-6.md`.
- **Sahitya:** Assisted with boundary value verification and UI error message checks.
- **Swati:** Assisted with agronomic constraint review and known-limits documentation.
- **Nisha:** Assisted with test execution log verification and Markdown table review.
- **Aditya Kumar:** Assisted with final report preview and portal submission checklist.
