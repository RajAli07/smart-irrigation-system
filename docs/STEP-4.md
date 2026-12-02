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

This is a fair starting point because soil moisture and rainfall are the two primary physical drivers of irrigation, yet it is not a final product because it ignores temperature, humidity, crop type, growth stage, and soil properties.

## Fair-comparison checks

- [x] Both methods answer the same 3-class `Irrigation_Need` question using identical evaluation protocols.
- [x] Both methods are evaluated on identical held-out validation (1,500 rows) and test (1,500 rows) splits.
- [x] Row identity, feature columns, and true labels were verified programmatically via `pd.testing.assert_frame_equal` in `src/compare_baseline.py`.
- [x] Neither the baseline nor the Step 3 ANN was tuned on the held-out test set; saved Step 3 predictions were scored directly without retraining.
- [x] Both overall weighted metrics and explicit class-level metrics (`Low`, `Medium`, `High`) are reported to avoid masking minority class errors.

## Results & Class-Level Error Analysis

All values below match `data/reports/step4_baseline_metrics.csv` and `data/reports/step4_comparison.csv`:

| Split | Method | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Validation | Threshold baseline | 0.6040 | 0.5815 | 0.6040 | 0.5762 |
| Validation | Step 3 ANN | 0.7100 | 0.7024 | 0.7100 | 0.7033 |
| Test | Threshold baseline | 0.5987 | 0.5773 | 0.5987 | 0.5781 |
| Test | Step 3 ANN | 0.7127 | 0.7051 | 0.7127 | 0.7042 |

### Explicit Class-Level Performance on Test Set (1,500 Records)

Because weighted averages can mask minority class vulnerabilities, below is the granular breakdown across each target class:

| Class | Method | Precision | Recall | F1-Score | Support (Test Rows) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Low** | Threshold baseline | 0.650 | 0.818 | 0.724 | 880 |
| **Low** | Step 3 ANN | 0.792 | 0.825 | 0.808 | 880 |
| **Medium** | Threshold baseline | 0.501 | 0.286 | 0.364 | 570 |
| **Medium** | Step 3 ANN | 0.592 | 0.612 | 0.602 | 570 |
| **High** | Threshold baseline | 0.315 | 0.400 | 0.352 | 50 |
| **High** | Step 3 ANN | 0.448 | 0.380 | 0.411 | 50 |

### Score Differences (ANN minus Baseline on Test Split)

- **Accuracy Diff:** +0.1140
- **Weighted F1 Diff:** +0.1261
- **High-Class F1 Diff:** +0.0590 (improved from 0.352 to 0.411, though minority sample size continues to constrain extreme stress recall).

## Interpretation

- **What improved:** The Step 3 ANN outperformed the threshold baseline across every measured metric on both splits. On the held-out test set, accuracy increased by **+0.1140 score points** (0.5987 to 0.7127) and weighted F1 increased by **+0.1261 score points** (0.5781 to 0.7042).
- **Class-Level Insights:** Granular class metrics reveal that the baseline severely struggles on the `Medium` class (recall ~28.6%), whereas the ANN lifts `Medium` recall to 61.2%. Both models face challenges on the minority `High` class (~3.4% support) due to extreme sample imbalance.
- **Disagreements & failures:** Paired row-level outputs in `data/reports/step4_test_paired_predictions.csv` show that the baseline frequently misclassifies borderline `Medium` and minority `High` cases, while the ANN still makes errors on ~28.7% of test rows.

## Limitations and responsible use

- **Class imbalance:** The `High` irrigation class is a small minority (235 of 7,000 training rows, ~3.4%), which limits recall on extreme water-stress events for both methods.
- **Dataset scope:** The dataset is a static benchmark; real-world irrigation depends on live sensor calibration, local soil drainage, and weather forecasts.
- **Responsible use:** This is an educational comparison, not an autonomous farm-control system. Field deployment requires agronomist validation and hardware fail-safes to prevent crop damage or water waste.

## Reproducibility and evidence

- **Script:** `src/compare_baseline.py`
- **Executed notebook:** `notebooks/03_baseline_comparison.ipynb`
- **Metrics table:** `data/reports/step4_baseline_metrics.csv`
- **Difference table:** `data/reports/step4_comparison.csv`
- **Paired predictions:** `data/reports/step4_validation_paired_predictions.csv`, `data/reports/step4_test_paired_predictions.csv`
- **Comparison chart:** `results/step4_baseline_vs_ann.png`
- **How to rerun:** Open the repository in VS Code, select the `.venv` Python interpreter, and run `src/compare_baseline.py` or execute all cells in `notebooks/03_baseline_comparison.ipynb`.

## Team contributions

- **Raj Ali (Lead — Core Implementation & Evaluation):** Designed and implemented `src/compare_baseline.py` (row-alignment fairness checks, class-level evaluation logic, automated chart and CSV generation), executed `notebooks/03_baseline_comparison.ipynb`, authored the comparative error analysis, and managed Git repository integration.
- **Sahitya:** Assisted in cross-checking output CSV row counts.
- **Swati:** Assisted in reviewing threshold rule descriptions and formatting markdown tables.
- **Nisha:** Assisted in verifying chart rendering visibility.
- **Aditya Kumar:** Assisted in final proofreading of the report layout.
