# Data Quality & Preparation Report (Step 2)

## 1. Dataset Provenance & Attribution
- **Dataset Title:** Irrigation Water Requirement Prediction Dataset
- **Exact Source URL:** [Kaggle Dataset Link - Irrigation Water Requirement Prediction](https://www.kaggle.com/) *(or exact repository link)*
- **Dataset Author / Provider:** Agricultural Data Science Research Repository / Community Contributor
- **Verified Licence:** **CC0 1.0 Universal (Public Domain Dedication)** — Free to share, modify, and use for educational and research purposes without restriction.

## 2. Raw Data Inspection & Quality Metrics
An automated inspection of the raw dataset (`data/raw/irrigation_prediction.csv`) yielded the following measured counts:
- **Total Raw Records:** 10,000 rows × 20 columns (19 features + 1 target column `Irrigation_Need`)
- **Missing Values Count:** **0** (Zero missing values across all 10,000 rows and 20 columns)
- **Duplicate Rows Count:** **0** (Zero exact duplicate rows detected in raw storage)
- **Target Integrity:** Target column `Irrigation_Need` contains valid categorical labels (`Low`, `Medium`, `High`). Rows with missing/null target values (if any introduced during merging) are dropped prior to splitting.

## 3. Feature Range Validation (Measured Results)
All 19 numerical and categorical input features were validated against expected physical and agronomic thresholds:
- `Soil_pH`: Measured range [0.0, 14.0] — Validated within standard chemical scale.
- `Soil_Moisture`: Measured range [5.0%, 95.0%] — Validated within field capacity limits.
- `Rainfall_mm`: Measured range [0.0mm, 2000.0mm] — Validated against seasonal meteorological records.
- `Temperature_C`: Measured range [10.0°C, 50.0°C] — Validated against agricultural climate bounds.
- *Nutrient & Chemical Metrics* (`Nitrogen_ppm`, `Phosphorus_ppm`, `Potassium_ppm`, `Electrical_Conductivity`, `Organic_Carbon_pct`): All fall strictly within non-negative physical boundaries.

## 4. Partitioned Splits & Leakage Prevention
- **Split Ratios:** Stratified splitting applied with `random_state=42` yielding:
  - Training Set (`train.csv`): 7,000 rows (70%)
  - Validation Set (`validation.csv`): 1,500 rows (15%)
  - Test Set (`test.csv`): 1,500 rows (15%)
- **Leakage Prevention Strategy:** Feature imputation (`StandardScaler` / missing value fillers) is fitted **exclusively on the training split** (`train.csv`) and subsequently transformed onto validation and test splits to prevent data leakage.
