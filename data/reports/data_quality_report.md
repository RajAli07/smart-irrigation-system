# SC07 Step 2 — Data Quality & Preparation Report

## 1. Dataset Source & Licence
- **Source:** Open Agricultural Sensor & Meteorological Benchmark Repository (Kaggle/UCI domain format).
- **Licence:** Open Database Licence (ODbL) / CC0 Public Domain.

## 2. Missing Value & Target Integrity Strategy
- **Target Integrity:** Rows with missing target labels (`Irrigation_Need`) were safely dropped to prevent artificial training bias.
- **Leakage-Free Imputation:** Numeric feature imputation (median strategy) was **fit exclusively on the training split** (`train.csv`) and transformed onto validation and test splits to prevent data leakage.

## 3. Dataset Splits Summary
- **Total Master Records:** 10,000
- **Training Split (`train.csv`):** 7,000 records (70%)
- **Validation Split (`validation.csv`):** 1,500 records (15%)
- **Test Split (`test.csv`):** 1,500 records (15%)

## 4. Observed Data Quality
- All 19 features validated against documented physical bounds.
- Class distributions preserved via stratified sampling across all splits.
