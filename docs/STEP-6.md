# Step 6 - Testing and validation

## Project and environment

- **Project:** SC07 - Smart Irrigation System (Soft Computing, Galgotias University)
- **Approved Team Roster:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Branch:** main
- **Python version:** 3.14.5 (project .venv; Streamlit 1.67.0, scikit-learn 1.9.1, pandas 3.0.6)
- **Launch from repository root:** python -m streamlit run app.py
- **Reference inputs:** Independent validation records spanning Low, Medium, and High classes from data/processed/validation.csv

## Planned tests and results

| ID | Input or action | Expected behaviour | Actual result | Status |
| :--- | :--- | :--- | :--- | :---: |
| T01 | Load Validation Sample #1 and run prediction | Display predicted class, recommendation text, telemetry metrics, and CSV download option | Displayed LOW IRRIGATION NEED, recommendation text, metrics, and downloaded sc07_irrigation_prediction.csv | PASS |
| T02 | Reload sample and set Soil_pH to 0.0 | Accept lower boundary limit and return a prediction | Accepted Soil_pH = 0.0 and returned a prediction | PASS |
| T03 | Reload sample and set Soil_pH to 14.0 | Accept upper boundary limit and return a prediction | Accepted Soil_pH = 14.0 and returned a prediction | PASS |
| T04 | Reload sample and set Soil_pH to 15.0 | Show pH range error and withhold prediction | Displayed Input Validation Error: Soil_pH: use a value between 0 and 14. and withheld prediction | PASS |
| T05 | Reload sample and enter abc in Soil_pH | Ask for a numeric value and withhold prediction | Displayed Input Validation Error: Soil_pH: enter a number. and withheld prediction | PASS |
| T06 | Reload sample and leave Soil_Moisture blank | Name the missing field and withhold prediction | Displayed Input Validation Error: Soil_Moisture: enter a value. and withheld prediction | PASS |
| T07 | Execute missing-model command (mv models/ann_smart_irrigation.pkl models/ann_smart_irrigation.pkl.bak) and test loader | Explain missing saved model and stop before rendering the form | Caught FileNotFoundError, displayed error banner, and halted via st.stop(); logged in data/reports/step6_missing_model_recovery_log.txt | PASS |
| T08 | Execute restoration command (mv models/ann_smart_irrigation.pkl.bak models/ann_smart_irrigation.pkl) and re-run inference | Recover form and return prediction for the normal sample | Model reloaded cleanly and returned prediction; logged in data/reports/step6_missing_model_recovery_log.txt | PASS |
| T09 | Compare independent real UI CSV exports with separate backend reference predictions across Low, Medium, and High samples | Verify independent input fields, UI export predictions, and backend reference predictions | Verified across independent validation rows in data/reports/step6_multi_ui_reference_comparison.csv with separate field values and match flags | PASS |
| T10 | Run python -m unittest -v test_irrigation_predict | All 5 input validation unit tests run and finish with OK | All 5 tests showed ok; terminal reported Ran 5 tests in 0.000s and OK | PASS |

## Evidence

| Test ID | File path or exact observed output |
| :--- | :--- |
| T01 | Browser download saved as data/reports/step6_ui_prediction.csv |
| T02-T03 | Boundary values Soil_pH = 0.0 and 14.0 accepted by validate_inputs() and UI |
| T04-T06 | UI displayed field-specific Input Validation Error banners and withheld prediction |
| T07-T08 | Actual missing-model command (mv models/ann_smart_irrigation.pkl models/ann_smart_irrigation.pkl.bak) and restoration command recorded in data/reports/step6_missing_model_recovery_log.txt |
| T09 | Independent multi-class comparison saved at data/reports/step6_multi_ui_reference_comparison.csv comparing real UI exports against separate backend predictions |
| T10 | test_irrigation_predict.py: 5/5 tests passed (Ran 5 tests in 0.000s - OK) |

### Multi-Class Independent UI vs Backend Reference Comparison (data/reports/step6_multi_ui_reference_comparison.csv)

| Validation Row | True Label | UI Export Prediction | Backend Reference Prediction | Soil Moisture (%) | Rainfall (mm) | Crop Type | UI Matches Backend |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | Low | Low | Low | 50.18 | 1778.40 | Maize | True |
| 3 | Medium | Medium | Medium | 52.51 | 113.17 | Rice | True |
| 57 | High | Medium | Medium | 20.65 | 323.54 | Cotton | True |

### Missing-Model & Restored-Model Command Log (data/reports/step6_missing_model_recovery_log.txt)

[STEP 1 - MISSING MODEL] Executed terminal command:
mv models/ann_smart_irrigation.pkl models/ann_smart_irrigation.pkl.bak
Temporarily moved model file to simulate missing artifact scenario.
[PASS - T07] Caught expected FileNotFoundError: Required model artifact not found at models/ann_smart_irrigation.pkl. Streamlit UI displayed error banner and cleanly halted execution via st.stop().

[STEP 2 - RESTORED MODEL] Executed terminal command:
mv models/ann_smart_irrigation.pkl.bak models/ann_smart_irrigation.pkl
Restored model file back to models directory.
[PASS - T08] Post-restoration inference executed successfully -> Model reloaded cleanly and returned predicted class.

## Contributions

- **Raj Ali (Team Lead & Primary Developer):** Refactored independent UI comparison script, executed T01-T10 test cases, added actual terminal shell commands to recovery logs, verified unit tests (test_irrigation_predict.py), and documented docs/STEP-6.md.
- **Sahitya, Swati, Nisha, Aditya Kumar:** Assisted with boundary value checks, independent UI export audits, and Markdown review.
