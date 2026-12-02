# SC07 Step 5 — Product V1 Report

## Team and project

- **Team Name:** AI Driven Farmers
- **Approved Team Roster:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Project Code & Title:** SC07 · Smart Irrigation System (Soft Computing, Galgotias University)
- **Repository Branch:** `main`

## User task

Farmers or agricultural field operators use the web interface to input real-time soil properties (pH, moisture, organic carbon, electrical conductivity), weather conditions (rainfall, temperature, humidity, sunlight hours, wind speed), and agronomic metadata (soil type, crop type, growth stage, season, irrigation type, water source, field area, mulching, previous irrigation, region). The application validates inputs and queries the saved ANN model to output a qualitative irrigation priority category (`Low`, `Medium`, `High`) with advisory guidance.

## Interface and method

- **Interface Type:** Streamlit Web Application (`app.py` with custom dark emerald theme in `.streamlit/config.toml`)
- **Entry File:** `app.py`
- **Saved Model:** `models/ann_smart_irrigation.pkl` (Multi-class MLP Classifier with StandardScaler pipeline; no training runs on prediction)
- **Input Schema:** 19 environmental, soil, and agronomic features (8 dataset-synced categorical dropdowns + 11 validated numeric inputs)
- **Output:** Categorical `Irrigation_Need` priority label (`Low`, `Medium`, `High`), qualitative operational advice, telemetry metrics, and downloadable CSV report

## Run instructions

1. Activate virtual environment: `source .venv/bin/activate` (Mac/Linux) or `.venv\Scripts\activate` (Windows)
2. Install dependencies: `.venv/bin/python -m pip install -r requirements-product-v1.txt`
3. Launch application: `.venv/bin/python -m streamlit run app.py`
4. Access locally in the browser at: `http://localhost:8501`

## Test evidence

| Test Case | Actual Input / Evidence Path | Expected Behaviour | Observed Behaviour | Pass/Fail |
| :--- | :--- | :--- | :--- | :---: |
| **Normal** | Validation Row #1 (`Loamy`, pH `8.04`, Moisture `50.18%`, Rain `1778.4 mm`, `Maize`) via UI preset | Accepts all 19 fields and displays saved ANN prediction | Displayed `LOW IRRIGATION NEED` recommendation card, telemetry metrics, and CSV download | Pass |
| **Boundary** | `Soil_pH = 0.0` and `14.0` in `test_irrigation_predict.py` (`test_ph_boundaries`) | Accepts exact boundary values `0.0` and `14.0` | Both `0.0` and `14.0` parsed cleanly (`ok` in `unittest`) | Pass |
| **Invalid or missing input** | `Soil_pH = -0.1`, `14.1`, `abc`, blank, `Soil_Moisture = 105.0`, missing `Rainfall_mm` | Rejects with clear field-specific `ValueError` without crashing | Displayed field-specific validation error banner in UI and passed all 5 unit tests (`OK`) | Pass |
| **Missing model/service** | Checked `load_model()` guard when `models/ann_smart_irrigation.pkl` is missing | Raises `FileNotFoundError` and halts UI cleanly | Caught exception, displayed clear `st.error` banner, and called `st.stop()` | Pass |
| **Same input through UI and inference code** | Validation Row #1 run via `src/check_product_prediction.py` vs Streamlit UI preset | Identical input produces identical predicted class (`Low`) | Both produced `predicted_class = Low` (`data/reports/step5_ui_reference_prediction.csv`) | Pass |

- **Unit Tests (`test_irrigation_predict.py`):** Verified normal inputs, pH boundaries (0–14), moisture percentage limits, missing fields, and negative values. Executed via `.venv/bin/python -m unittest test_irrigation_predict -v` (All 5 tests passed successfully).
- **Interface & Inference Consistency Check (`src/check_product_prediction.py`):** Validated that identical validation records passed through the UI script and raw backend inference produce matching predictions, saved to `data/reports/step5_ui_reference_prediction.csv`.

## Screenshots and evidence

### 1. Product V1 Input Form & Dropdown Interface

![SC07 Input Form](evidence/step5/01_input_form.png)

### 2. Successful ANN Inference Result & Telemetry Summary

![SC07 Prediction Result](evidence/step5/02_prediction_result.png)

### 3. Input Validation Error Handling

![SC07 Validation Error](evidence/step5/03_validation_error.png)

## Advisory limits and responsible use

- **Qualitative Category Only (No Valve-Duration Measurement):** The displayed recommendation (`Low`, `Medium`, or `High` irrigation need) is strictly a high-level decision-support priority derived from classification labels—it is **not** a calibrated volumetric water requirement (litres/mm), timed valve-duration command (minutes), or automated pump control signal.
- **Educational Scope:** This is an academic soft computing prototype trained on an open agricultural benchmark dataset (`irrigation_prediction.csv`). Real-world farm deployment requires localized soil-moisture sensor calibration, hydraulic flow-rate measurements, and agronomist validation.

## Team contributions

- **Raj Ali (Team Lead & Primary Developer):** Architected and implemented the entire end-to-end Product V1 system—including the inference & input validation engine (`src/predict_irrigation.py`), the interactive Streamlit web application (`app.py`) with dataset-synced dropdowns and custom theme (`.streamlit/config.toml`), UI-to-backend consistency verification (`src/check_product_prediction.py`), automated unit tests (`test_irrigation_predict.py`), dependency configuration (`requirements-product-v1.txt`), visual evidence capture, and Git branch/repository management.
- **Sahitya:** Assisted with input range boundary verification and manual UI form testing.
- **Swati:** Assisted with agronomic feature label descriptions and domain limitation notes.
- **Nisha:** Assisted with test case execution logs and report formatting review.
- **Aditya Kumar:** Assisted with final Markdown preview verification and portal submission checklist review.
