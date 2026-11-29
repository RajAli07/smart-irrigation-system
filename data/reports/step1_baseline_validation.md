# SC07 Step 1 — Threshold Baseline Validation Results

**Evaluation Dataset:** `data/processed/validation.csv` (1,500 records)
**Baseline Rule:**
- **High:** `Soil_Moisture < 20%` AND `Rainfall_mm < 500 mm`
- **Low:** `Soil_Moisture >= 40%` OR `Rainfall_mm >= 1200 mm`
- **Medium:** All other cases

## Overall Accuracy
- **Validation Accuracy:** `0.6040` (60.40%)

## Classification Report
```text
precision    recall  f1-score   support

         Low       0.65      0.82      0.73       880
      Medium       0.50      0.29      0.36       570
        High       0.32      0.40      0.36        50

    accuracy                           0.60      1500
   macro avg       0.49      0.50      0.48      1500
weighted avg       0.58      0.60      0.58      1500
```

## Confusion Matrix
```text
               Pred_Low  Pred_Medium  Pred_High
Actual_Low          723          149          8
Actual_Medium       373          163         34
Actual_High          13           17         20
```

## Takeaway
This simple two-feature rule-based baseline establishes a clear benchmark for Step 1 and demonstrates why multi-feature learning (Step 3 ANN model) is required to capture complex soil, crop, and weather interactions.
