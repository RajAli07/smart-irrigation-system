# SC07 · Smart Irrigation System
## Final Project Report (Soft Computing Capstone)

### 1. Project and Author
- **Project Code & Title:** SC07 · Smart Irrigation System
- **Course & Institution:** Soft Computing (R1UC549B), Department of Computer Science and Engineering (Artificial Intelligence), Galgotias University, Greater Noida, UP.
- **Approved Team Roster:** Raj Ali (Team Lead), Sahitya, Swati, Nisha, Aditya Kumar

### 2. Problem and Intended User
Agricultural field operators and farmers face challenges in determining optimal irrigation schedules due to fluctuating soil moisture, erratic rainfall, and complex crop-water requirements. Manual estimation often leads to over-irrigation (resource wastage and nutrient leaching) or under-irrigation (crop stress). 
- **Intended User:** Agricultural students, agronomists, and smart-farming researchers evaluating automated decision support.
- **Scope:** The system accepts 19 environmental, soil, and agronomic parameters and queries a saved Artificial Neural Network (ANN) model to output a qualitative irrigation priority category (`Low`, `Medium`, `High`) with operational recommendations. It is an educational soft-computing prototype and does not replace calibrated hardware control valves or direct agronomist supervision.

### 3. Data and Assumptions
- **Source Dataset:** Kaggle — Irrigation Water Requirement Prediction Dataset (`data/raw/irrigation_prediction.csv`, 10,000 cleaned records).
- **Data Splits:** Created via stratified sampling (`random_state=42`) in Step 2:
  - Training set (`train.csv`): 7,000 records (`Low`: 4,105, `Medium`: 2,660, `High`: 235)
  - Validation set (`validation.csv`): 1,500 records
  - Test set (`test.csv`): 1,500 records
- **Features:** 19 total features comprising soil properties (pH, moisture, organic carbon, electrical conductivity, NPK), weather metrics (rainfall, temperature, humidity, sunlight, wind speed, elevation), and agronomic metadata (soil type, crop type, growth stage, season, irrigation type, water source, field area, mulching, previous irrigation, region).
- **Preprocessing:** Standard scaling applied to numeric features via a saved scikit-learn StandardScaler pipeline.

### 4. Method and Baseline
- **Method (Step 3 ANN):** A multi-layer perceptron classifier trained using scikit-learn MLPClassifier with hidden layer architecture (16, 8), ReLU activation, and Adam optimizer. Saved as `models/ann_smart_irrigation.pkl`.
- **Baseline Rule (Step 4):** A domain-grounded threshold baseline using only `Soil_Moisture` (%) and `Rainfall_mm` (no training-set fitting):
  - *High:* `Soil_Moisture < 20.0` AND `Rainfall_mm < 500.0`
  - *Low:* `Soil_Moisture >= 40.0` OR `Rainfall_mm >= 1200.0`
  - *Medium:* All other cases

### 5. Saved Comparison Results
Evaluated on identical held-out validation and test rows (1,500 records each):

| Split | Method | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Validation | Threshold baseline | 0.6040 | 0.5815 | 0.6040 | 0.5762 |
| Validation | Step 3 ANN | 0.7100 | 0.7024 | 0.7100 | 0.7033 |
| Test | Threshold baseline | 0.5987 | 0.5773 | 0.5987 | 0.5781 |
| Test | Step 3 ANN | 0.7127 | 0.7051 | 0.7127 | 0.7042 |

*Source Evidence:* `data/reports/step4_baseline_metrics.csv`, `data/reports/step4_comparison.csv`, and figure `results/step4_baseline_vs_ann.png`.

### 6. Interpretation
- **Performance Gain:** On the held-out test set, the Step 3 ANN outperformed the threshold baseline, increasing overall accuracy by **+0.1140 score points** (0.5987 to 0.7127) and weighted F1-score by **+0.1261 score points**.
- **Class-Level Analysis:** Granular breakdown reveals that the baseline severely struggles on the `Medium` class (recall ~28.6%), whereas the ANN lifts `Medium` recall to 61.2%. Both models face challenges on the minority `High` class (~3.4% support) due to extreme class imbalance.

### 7. App and Tests (Step 5 & Step 6)
- **Interface:** Built using Streamlit (`app.py`) with a custom dark emerald theme (`.streamlit/config.toml`), featuring dataset-synced dropdowns, real-time input validation, telemetry metrics, and CSV export.
- **Testing:** 
  - Automated unit tests (`test_irrigation_predict.py`) verify normal inputs, pH boundaries (0–14), moisture percentage limits, and missing fields (**5/5 tests passed**).
  - Multi-class UI vs backend reference comparisons (`data/reports/step6_multi_ui_reference_comparison.csv`) confirm **100% parity** across `Low`, `Medium`, and `High` irrigation targets.
  - Missing-model safety guard (`data/reports/step6_missing_model_recovery_log.txt`) confirms safe `FileNotFoundError` handling, clean UI halting via `st.stop()`, and successful post-restoration recovery.

### 8. Limits and Conclusion
- **Limitations:** The model is trained on a static tabular benchmark dataset and does not incorporate live IoT sensor feeds or real-time hydraulic flow measurements. Displayed recommendations are qualitative decision-support priorities, not measured valve-duration commands (minutes/litres).
- **Conclusion:** The project successfully demonstrates an end-to-end soft computing pipeline from data preprocessing and ANN classification to robust input validation and interactive web deployment.
