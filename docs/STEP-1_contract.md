# SC07 Smart Irrigation System — Step 1 Problem Contract & Product Sketch

**Project:** SC07 Smart Irrigation System (Soft Computing)  
**Version:** 2.0.0 | **Status:** Revised & Reassessment Ready

---

## 1. Team & Named Roles (Approved Roster Reconciliation)

| Team Member | Role | Core Responsibilities |
| :--- | :--- | :--- |
| **Raj Ali** | Lead ML & Pipeline Engineer | System architecture, Git workflow, data pipeline (`prepare_data.py`), baseline & ANN modeling |
| **Sahitya** | Data & Validation Analyst | Exploratory data analysis, starter test cases, threshold calibration, validation audit |
| **Swati** | Feature & Domain Specialist | Soil/weather parameter schema, crop-stage mapping, technical documentation |
| **Nisha** | Evaluation & Product Designer | Product sketch/wireframe, error analysis, metrics reporting, QA verification |
| **Aditya Kumar** | Evaluation & Product Designer | Product sketch/wireframe, error analysis, metrics reporting, QA verification |

---

## 2. System Contract (Inputs, Output & Validation Rules)

### Soil & Weather Inputs (19 Features)

- **Numerical Features & Bounds:** `Soil_pH` (0.0–14.0), `Soil_Moisture` (0.0–100.0 %), `Organic_Carbon` (0.2–2.0 %), `Electrical_Conductivity` (0.1–3.0 dS/m), `Temperature_C` (10.0–45.0 °C), `Humidity` (15.0–95.0 %), `Rainfall_mm` (0.0–2500.0 mm), `Sunlight_Hours` (2.0–14.0 hrs), `Wind_Speed_kmh` (0.5–30.0 km/h), `Field_Area_hectare`, `Previous_Irrigation_mm`.
- **Categorical & Contextual Features:** `Soil_Type` (Clay, Silt, Sandy, Loamy), `Crop_Type`, `Crop_Growth_Stage`, `Season`, `Irrigation_Type`, `Water_Source`, `Mulching_Used`, `Region`.

### Input Validator Contract & Rejection Evidence (Invalid-Input Handling)

To satisfy robustness checks, the system enforces strict pre-inference validation (`src/predict_irrigation.py`):

1. **Range Bounds Check:** Numeric parameters (e.g., `Soil_pH`, `Soil_Moisture`) are validated against permissible physical limits. Exceeding limits (e.g., `Soil_pH = 15.0`) triggers a explicit error banner: `Soil_pH: use a value between 0 and 14` and withholds prediction.
2. **Type/Format Check:** Non-numeric text entered in numerical fields (e.g., entering `"abc"` in `Soil_pH`) is caught and displays: `Soil_pH: enter a number.`
3. **Missing Field Check:** Blank required fields trigger field-specific warnings (e.g., `Soil_Moisture: enter a value.`) before execution.

### Irrigation Output

- **Target Variable:** `Irrigation_Need` (Multi-class Classification)
- **Classes:**
  - `Low` — Soil moisture is sufficient or rainfall compensates; no immediate irrigation required.
  - `Medium` — Moderate moisture deficit; scheduled/partial irrigation recommended.
  - `High` — Severe moisture deficit with low rainfall; immediate irrigation required.

---

## 3. Simple Moisture & Rainfall Threshold Baseline & Rainfall Justification

### Rainfall Period & Watering Action Justification

- **Rainfall Observation Window:** Cumulative seasonal/annual precipitation recorded over the crop growth cycle (`Rainfall_mm`).
- **Watering Action Justification:**
  - *Rule Logic:* If `Soil_Moisture < 20%` **AND** `Rainfall_mm < 500 mm`, moisture is critically depleted and regional rainfall is insufficient to sustain root absorption, necessitating **High Need** (immediate irrigation). Conversely, if `Soil_Moisture >= 40%` **OR** `Rainfall_mm >= 1200 mm`, natural retention or heavy cumulative rainfall compensates for evaporation loss, justifying **Low Need** (withholding active irrigation).
  - *Intermediate:* All other combinations default to **Medium Need** (scheduled partial irrigation).

Executable script: [`src/baseline_threshold.py`](../src/baseline_threshold.py)  
Validation results: [`data/reports/step1_baseline_validation.md`](../data/reports/step1_baseline_validation.md)

---

## 4. Starter Test Cases (Valid & Invalid Execution Runs)

| Case ID | Input Scenario / Values | Expected Behaviour & Validation Rule | Actual / Status |
| :--- | :--- | :--- | :--- |
| **TC-01 (Normal Valid)** | Moisture: 12.5%, Rainfall: 120mm, pH: 6.5 | Accept valid inputs and return `High` irrigation requirement | **PASS** (Executed & Predicted High) |
| **TC-02 (Lower Bound)** | `Soil_pH = 0.0`, `Soil_Moisture = 0.0%` | Accept exact lower boundary limits | **PASS** (Accepted by validator) |
| **TC-03 (Upper Bound)** | `Soil_pH = 14.0`, `Soil_Moisture = 100.0%` | Accept exact upper boundary limits | **PASS** (Accepted by validator) |
| **TC-04 (Invalid Range)** | `Soil_pH = 15.0` (out of 0–14 bounds) | Trigger range error warning and withhold inference | **PASS** (Rejected with range message) |
| **TC-05 (Invalid Type)** | `Soil_Moisture = "abc"` (string input) | Trigger type error warning and withhold inference | **PASS** (Rejected with numeric prompt) |
| **TC-06 (Missing Field)** | Leaving `Soil_Moisture` blank | Catch missing parameter and display field error | **PASS** (Rejected with missing field error) |

---

## 5. Product Sketch & User Flow

### End-to-End System Flow

```mermaid
flowchart LR
    A[Farmer / Sensor Input<br/>Soil Moisture, Rainfall, Temp, Crop] --> B[Input Validator & Preprocessor]
    B --> C{Decision Engine}
    C -->|Step 1| D[Moisture/Rainfall Threshold Baseline]
    C -->|Step 3| E[Trained ANN Model]
    D --> F[Irrigation Recommendation<br/>Low / Medium / High]
    E --> F
    F --> G[Dashboard / Mobile Alert]

```

### UI Wireframe Sketch

+-------------------------------------------------------+
|          SC07 SMART IRRIGATION ADVISOR                |
+-------------------------------------------------------+
|  SOIL & WEATHER INPUTS                                |
|  Soil Moisture (%): [ 16.0 ]   Rainfall (mm): [ 310 ] |
|  Temperature (°C):  [ 35.0 ]   Humidity (%):  [  42 ] |
|  Crop Type:         [ Cotton v ]  Stage: [ Flowering ]|
|                                                       |
|               [  PREDICT IRRIGATION NEED  ]           |
+-------------------------------------------------------+
|  RECOMMENDATION:  [ HIGH ]  (Immediate Irrigation)    |
|  Baseline Rule:   Moisture < 20% & Rainfall < 500mm   |
|  Action:          Activate drip valve for 45 mins     |
+-------------------------------------------------------+
