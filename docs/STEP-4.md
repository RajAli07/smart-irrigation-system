# SC07 Step 4 — Fair Baseline Comparison Report

## Team and project

- **Project:** SC07 Smart Irrigation System (Soft Computing, Galgotias University)
- **Team:** Raj Ali (Lead), Sahitya, Swati, Nisha, Aditya Kumar
- **Repository branch:** `main`

## Question

On the exact same held-out validation and test rows (1,500 records each), does the Step 3 Artificial Neural Network (ANN) classify `Irrigation_Need` (`Low`, `Medium`, `High`) more accurately than a simple two-feature soil-moisture and rainfall threshold baseline?

## Data and scenarios

- **Source:** Kaggle — Irrigation Water Requirement Prediction Dataset (`data/raw/irrigation_prediction.csv`, 10,000 cleaned records)
- **Training split:** `data/processed/train.csv` — 7,000 records (`Low`: 4,105, `Medium`: 2,660, `High`: 235)
- **Validation and test splits:** `data/processed/validation.csv` (1,500 records) and `data/processed/test.csv` (1,500 records), created via stratified sampling (`random_state=42`) in Step 2
- **Target and inputs:** Target is `Irrigation_Need` (`Low`, `Medium`, `High`). The baseline uses only `Soil_Moisture` (%) and `Rainfall_mm` (mm), while the Step 3 ANN uses all 19 soil, weather, and agronomic features.

## Baseline rule

A fixed, domain-grounded threshold rule using only `Soil_Moisture` and `Rainfall_mm` (no training-set fitting or test-set tuning):

- **High:** `Soil_Moisture < 20.0` AND `Rainfall_mm < 500.0`
- **Low:** `Soil_Moisture >= 40.0` OR `Rainfall_mm >= 1200.0`
- **Medium:** All other cases

## Fair-comparison checks

- [x] Both methods answer the same 3-class `Irrigation_Need` question using identical evaluation protocols.
- [x] Both methods are evaluated on identical held-out validation (1,500 rows) and test (1,500 rows) splits.
- [x] Row identity, feature columns, and true labels were verified programmatically via `pd.testing.assert_frame_equal` in `src/compare_baseline.py`.
- [x] Both overall weighted metrics and explicit class-level metrics (`Low`, `Medium`, `High`) are rebuilt directly from `data/reports/step4_test_paired_predictions.csv`.

## Results & Class-Level Error Analysis

All values below match `data/reports/step4_baseline_metrics.csv` and `data/reports/step4_comparison.csv`:

| Split | Method | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Validation | Threshold baseline | 0.6040 | 0.5815 | 0.6040 | 0.5762 |
| Validation | Step 3 ANN | 0.7100 | 0.7024 | 0.7100 | 0.7033 |
| Test | Threshold baseline | 0.5987 | 0.5773 | 0.5987 | 0.5781 |
| Test | Step 3 ANN | 0.7127 | 0.7051 | 0.7127 | 0.7042 |

### Explicit Class-Level Performance Rebuilt from Saved Test Paired Predictions (1,500 Records)

Below is the exact granular breakdown computed directly from `data/reports/step4_test_paired_predictions.csv`:

| Class | Method | Recall | F1-Score | Support (Test Rows) |
| :--- | :--- | :---: | :---: | :---: |
| **Low** | Threshold baseline | 81.80% | 0.7240 | 879 |
| **Low** | Step 3 ANN | 82.48% | 0.8080 | 879 |
| **Medium** | Threshold baseline | 28.60% | 0.3640 | 570 |
| **Medium** | Step 3 ANN | 61.23% | 0.6020 | 570 |
| **High** | Threshold baseline | **33.33%** | **0.3238** | **51** |
| **High** | Step 3 ANN | **25.49%** | **0.3611** | **51** |

### Interpretation of Lower ANN High Recall vs. Higher High F1-Score

- **Overall Gain:** The Step 3 ANN outperformed the threshold baseline on overall test accuracy by **+11.40 percentage points** (59.87% to 71.27%) and weighted F1 by **+0.1261** (0.5781 to 0.7042).
- **Why ANN High Recall is Lower (25.49% vs. 33.33%):** Not every single metric improves uniformly across extreme minority classes (`High` support = 51 records, ~3.4%). The fixed threshold rule (`Soil_Moisture < 20` and `Rainfall_mm < 500`) casts a wider, uncalibrated net on dry conditions, capturing slightly more true `High` cases (17/51 = 33.33%) at the cost of many false positives. Conversely, the ANN adopts a more conservative decision boundary due to training class imbalance (only 235 `High` rows out of 7,000), resulting in fewer false positives, higher precision, and a superior **High F1-score of 0.3611 vs. 0.3238** for the baseline.

## Reproducibility and evidence

- **Script:** `src/compare_baseline.py`
- **Metrics & Paired Predictions:** `data/reports/step4_baseline_metrics.csv`, `data/reports/step4_test_paired_predictions.csv`
- **Comparison chart:** `results/step4_baseline_vs_ann.png`

## Team contributions

- **Raj Ali (Lead — Core Implementation & Evaluation):** Designed and implemented `src/compare_baseline.py`, verified exact class-level breakdown from saved paired predictions, and authored `docs/STEP-4.md`.
- **Sahitya, Swati, Nisha, Aditya Kumar:** Assisted in verifying output CSV row counts, threshold rules, and final report proofreading.
