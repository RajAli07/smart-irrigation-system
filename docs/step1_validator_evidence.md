# SC07 Step 1 — Input Validator & Test Run Evidence

## 1. Validator Implementation Overview

The input validation logic is housed in `src/predict_irrigation.py` (`validate_inputs` function). It enforces strict pre-inference checks across all 19 soil, weather, and agronomic features:

- **Range Boundaries:** Ensures numeric features fall within documented physical limits (e.g., `Soil_pH`: 0.0 to 14.0, `Soil_Moisture`: 0.0 to 100.0%).
- **Type Checking:** Detects non-numeric strings in numeric fields.
- **Missing Field Detection:** Flags required empty fields.

## 2. Saved Valid and Invalid Test Runs

| Test ID | Input Scenario / Values | Validator Expected Behaviour | Actual Observed Output / Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **VR-01 (Valid Normal)** | pH: 6.5, Moisture: 28.5%, Rainfall: 120mm | Accept values and pass to model/baseline | Accepted successfully; proceeded to inference | **PASS** |
| **VR-02 (Valid Boundary)** | `Soil_pH = 0.0`, `Soil_Moisture = 0.0%` | Accept exact lower boundary limits | Accepted successfully | **PASS** |
| **VR-03 (Valid Boundary)** | `Soil_pH = 14.0`, `Soil_Moisture = 100.0%` | Accept exact upper boundary limits | Accepted successfully | **PASS** |
| **IR-01 (Range Violation)** | `Soil_pH = 15.0` (above upper bound) | Reject input and display range message | `Soil_pH: use a value from 0 to 14.` (Inference withheld) | **PASS** |
| **IR-02 (Type Violation)** | `Soil_Moisture = "abc"` (string text) | Reject input and prompt for numeric entry | `Soil_Moisture: enter a number.` (Inference withheld) | **PASS** |
| **IR-03 (Missing Field)** | Leaving `Soil_Rainfall` blank | Catch missing parameter and display error | `Rainfall_mm: enter a value.` (Inference withheld) | **PASS** |

## 3. Rainfall Period & Watering Action Justification

- **Rainfall Observation Period:** Cumulative precipitation recorded over the seasonal crop growth cycle (`Rainfall_mm`, range 0.0–2500.0 mm).
- **Watering Action Justification:**
  - *High Need (`Soil_Moisture < 20%` AND `Rainfall_mm < 500 mm`):* Indicates severe root-zone moisture deficit combined with insufficient seasonal precipitation, necessitating immediate active irrigation.
  - *Low Need (`Soil_Moisture >= 40%` OR `Rainfall_mm >= 1200 mm`):* Reflects adequate natural moisture retention or heavy seasonal recharge compensating for evapotranspiration, allowing active irrigation to be withheld.
  - *Medium Need:* All other intermediate conditions requiring scheduled partial watering.
