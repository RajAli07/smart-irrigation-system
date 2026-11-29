# SC07 Smart Irrigation System — Step 1 Problem Contract & Product Sketch

**Project:** SC07 Smart Irrigation System (Soft Computing)  
**Version:** 1.0.0 | **Status:** Finalized for Reassessment

---

## 1. Team & Named Roles

| Team Member | Role | Core Responsibilities |
| :--- | :--- | :--- |
| **Raj Ali** | Lead ML & Pipeline Engineer | System architecture, Git workflow, data pipeline (`prepare_data.py`), baseline & ANN modeling |
| **Sahitya** | Data & Validation Analyst | Exploratory data analysis, starter test cases, threshold calibration, validation audit |
| **Swati** | Feature & Domain Specialist | Soil/weather parameter schema, crop-stage mapping, technical documentation |
| **Nisha** | Evaluation & Product Designer | Product sketch/wireframe, error analysis, metrics reporting, QA verification |
| **Adiya Kumar** | Evaluation & Product Designer | Product sketch/wireframe, error analysis, metrics reporting, QA verification |

---

## 2. System Contract (Inputs & Output)

### Soil & Weather Inputs

| Feature | Category | Unit / Type | Typical Range / Values |
| :--- | :--- | :--- | :--- |
| `Soil_Type` | Soil | Categorical | Clay, Silt, Sandy, Loamy |
| `Soil_pH` | Soil | pH scale | 5.0 – 8.5 |
| `Soil_Moisture` | Soil | Percentage (%) | 5.0 – 65.0 |
| `Organic_Carbon` | Soil | Percentage (%) | 0.2 – 2.0 |
| `Electrical_Conductivity` | Soil | dS/m | 0.1 – 3.0 |
| `Temperature_C` | Weather | °C | 10.0 – 45.0 |
| `Humidity` | Weather | Percentage (%) | 15.0 – 95.0 |
| `Rainfall_mm` | Weather | mm | 0.0 – 2500.0 |
| `Sunlight_Hours` | Weather | Hours/day | 2.0 – 14.0 |
| `Wind_Speed_kmh` | Weather | km/h | 0.5 – 30.0 |
| `Crop_Type`, `Crop_Growth_Stage`, `Season`, `Irrigation_Type`, `Water_Source`, `Field_Area_hectare`, `Mulching_Used`, `Previous_Irrigation_mm`, `Region` | Agronomic Context | Mixed | Contextual farm & crop metadata |

### Irrigation Output

* **Target Variable:** `Irrigation_Need` (Multi-class Classification)
* **Classes:**
  * `Low` — Soil moisture is sufficient or rainfall compensates; no immediate irrigation required.
  * `Medium` — Moderate moisture deficit; scheduled/partial irrigation recommended.
  * `High` — Severe moisture deficit with low rainfall; immediate irrigation required.

---

## 3. Simple Moisture & Rainfall Threshold Baseline

Before training any ML/ANN model, we define a transparent, rule-based baseline using only the two primary physical drivers (`Soil_Moisture` and `Rainfall_mm`):

* **High Need:** `Soil_Moisture < 20%` AND `Rainfall_mm < 500 mm`
* **Low Need:** `Soil_Moisture >= 40%` OR `Rainfall_mm >= 1200 mm`
* **Medium Need:** All intermediate soil moisture and rainfall conditions

Executable script: [`src/baseline_threshold.py`](../src/baseline_threshold.py)  
Validation results: [`data/reports/step1_baseline_validation.md`](../data/reports/step1_baseline_validation.md)

---

## 4. Starter Test Cases

| Case ID | Soil Moisture (%) | Rainfall (mm) | Temp (°C) | Crop & Stage | Expected `Irrigation_Need` | Rationale |
| :--- | :---: | :---: | :---: | :--- | :---: | :--- |
| **TC-01** | 12.5 | 120.0 | 38.5 | Wheat (Sowing) | **High** | Very dry soil + minimal rainfall + high heat |
| **TC-02** | 16.0 | 310.0 | 35.0 | Cotton (Flowering) | **High** | Moisture below 20% threshold with low rain |
| **TC-03** | 28.0 | 650.0 | 29.0 | Maize (Vegetative) | **Medium** | Moderate moisture and moderate rainfall |
| **TC-04** | 34.5 | 820.0 | 26.5 | Rice (Vegetative) | **Medium** | Mid-range moisture requiring scheduled watering |
| **TC-05** | 48.0 | 900.0 | 24.0 | Wheat (Harvest) | **Low** | High soil moisture (>= 40%) |
| **TC-06** | 32.0 | 1650.0 | 22.0 | Cotton (Harvest) | **Low** | Heavy rainfall (>= 1200 mm) offsets irrigation need |

---

## 5. Product Sketch & User Flow

### End-to-End System Flow

flowchart LR
    A[Farmer / Sensor Input<br/>Soil Moisture, Rainfall, Temp, Crop] --> B[Input Validator & Preprocessor]
    B --> C{Decision Engine}
    C -->|Step 1| D[Moisture/Rainfall Threshold Baseline]
    C -->|Step 3| E[Trained ANN Model]
    D --> F[Irrigation Recommendation<br/>Low / Medium / High]
    E --> F
    F --> G[Dashboard / Mobile Alert]

UI Wireframe Sketch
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
