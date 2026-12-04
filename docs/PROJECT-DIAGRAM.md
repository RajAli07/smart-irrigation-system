# SC07 Smart Irrigation System - Project Diagram

## 1. End-to-end project architecture (Steps 1 to 6)

```mermaid
flowchart TD
  USER(("Farmer / User"))
  RAW[("data/raw/irrigation_prediction.csv<br/>Raw dataset")]

  subgraph S2["STEP 2 - Data Preparation"]
    NB1["notebooks/01_data_inspection.ipynb"]
    PREP["src/prepare_data.py<br/>clean_data, create_stratified_splits,<br/>run_pipeline"]
    CLEAN[("irrigation_clean.csv")]
    TRAIN[("train.csv")]
    VAL[("validation.csv")]
    TEST[("test.csv")]
    DQ["data_quality_report.md"]
  end

  subgraph S1["STEP 1 - Problem Contract and Baseline"]
    CON["docs/STEP-1_contract.md<br/>Roles, inputs/output contract,<br/>starter test cases, product sketch"]
    BASE["src/baseline_threshold.py<br/>predict_threshold, run_baseline<br/>Moisture + rainfall rule"]
    BVAL["step1_baseline_validation.md<br/>Accuracy, report, confusion matrix"]
  end

  subgraph S3["STEP 3 - ANN Model"]
    NB2["notebooks/02_ann_model.ipynb"]
    TR["src/train_ann.py<br/>load_split, metric_row, show_confusion_matrix<br/>Pipeline: StandardScaler + MLPClassifier"]
    MODEL[("models/ann_smart_irrigation.pkl")]
    META["models/ann_model_metadata.json"]
    M3["step3_ann_metrics.csv"]
    P3["step3_validation_predictions.csv<br/>step3_test_predictions.csv"]
    PL3["results: step3_ann_loss_curve.png<br/>step3 validation and test confusion matrices"]
    R3["data/reports/STEP-3_report.md"]
  end

  subgraph S4["STEP 4 - Fair Baseline vs ANN Comparison"]
    NB3["notebooks/03_baseline_comparison.ipynb"]
    CMP["src/compare_baseline.py<br/>read_checked_csv, check_labels,<br/>predict_threshold_baseline, score,<br/>make_chart, main"]
    M4["step4_baseline_metrics.csv<br/>step4_comparison.csv"]
    PP4["step4_validation_paired_predictions.csv<br/>step4_test_paired_predictions.csv"]
    CH4["results/step4_baseline_vs_ann.png"]
    D4["docs/STEP-4.md"]
  end

  subgraph S5["STEP 5 - Product V1 (Streamlit)"]
    PRED["src/predict_irrigation.py<br/>validate_inputs, load_model,<br/>predict_irrigation"]
    APP["app.py - Streamlit UI<br/>cached_model, load_dropdown_options"]
    CFG[".streamlit/config.toml<br/>requirements-product-v1.txt"]
    CHK["src/check_product_prediction.py"]
    REF["step5_ui_reference_prediction.csv"]
    SHOTS["docs/evidence/step5<br/>01_input_form.png<br/>02_prediction_result.png<br/>03_validation_error.png"]
    D5["docs/STEP-5.md"]
  end

  subgraph S6["STEP 6 - Testing and Validation"]
    UT["test_irrigation_predict.py<br/>unittest: IrrigationValidationTests"]
    UIDL["step6_ui_prediction.csv<br/>UI download of normal case"]
    MUL["step6_multi_ui_reference_comparison.csv<br/>Multi-class UI vs backend parity"]
    RECLOG["step6_missing_model_recovery_log.txt<br/>Missing & restored command log"]
    CMP6["src/compare_step6_predictions.py<br/>read_prediction, main (math.isclose)"]
    D6["docs/STEP-6.md<br/>Tests, failures, fixes, known limits"]
  end

  RAW --> NB1
  RAW --> PREP
  PREP --> CLEAN
  CLEAN --> TRAIN
  CLEAN --> VAL
  CLEAN --> TEST
  PREP -.-> DQ

  CON --> BASE
  VAL -->|"evaluated on"| BASE
  BASE --> BVAL

  TRAIN --> TR
  VAL --> TR
  TEST --> TR
  NB2 -.-> TR
  TR --> MODEL
  TR --> META
  TR --> M3
  TR --> P3
  TR --> PL3
  TR -.-> R3

  TRAIN --> CMP
  VAL --> CMP
  TEST --> CMP
  P3 -->|"ANN predictions"| CMP
  NB3 -.-> CMP
  CMP --> M4
  CMP --> PP4
  CMP --> CH4
  CMP -.-> D4

  MODEL --> PRED
  PRED --> APP
  TRAIN -->|"dropdown options"| APP
  VAL -->|"sample record"| APP
  CFG -.-> APP
  USER -->|"enters soil and weather inputs"| APP
  APP -->|"irrigation prediction"| USER
  PRED --> CHK
  VAL --> CHK
  CHK --> REF
  APP --> SHOTS
  SHOTS -.-> D5

  PRED -->|"validate_inputs"| UT
  APP --> UIDL
  APP --> MUL
  RECLOG -.-> D6
  REF --> CMP6
  UIDL --> CMP6
  UT -.-> D6
  CMP6 -.-> D6

  classDef data fill:#E6F1FB,stroke:#185FA5,color:#0C447C
  classDef script fill:#EEEDFE,stroke:#534AB7,color:#3C3489
  classDef model fill:#FAEEDA,stroke:#854F0B,color:#633806
  classDef report fill:#E1F5EE,stroke:#0F6E56,color:#085041
  classDef ui fill:#FAECE7,stroke:#993C1D,color:#712B13
  classDef nb fill:#F1EFE8,stroke:#5F5E5A,color:#444441

  class RAW,CLEAN,TRAIN,VAL,TEST,REF,UIDL,MUL data
  class PREP,BASE,TR,CMP,PRED,CHK,CMP6,UT script
  class MODEL,META model
  class DQ,CON,BVAL,R3,M3,P3,PL3,M4,PP4,CH4,D4,D5,D6,SHOTS,RECLOG report
  class APP,CFG,USER ui
  class NB1,NB2,NB3 nb
```

**Legend:** blue = data files, purple = scripts, orange = trained model, green = reports and results, red = UI / user, grey = notebooks.

## 2. Git branch and pull request workflow

```mermaid
flowchart LR
  I["Initial commit 1ac3169<br/>README edits"] --> B2["step-2-data-pipeline<br/>inspection notebook + prepare_data.py"]
  B2 --> B3["step-3-ann-model<br/>ANN training + technical report"]
  B3 --> PR1{{"PR 1 merged<br/>9c5a36d"}}
  PR1 --> PR2{{"PR 2 merged ca1fc5a<br/>fix-step-2-files<br/>24 tracked files"}}
  PR2 --> PR3{{"PR 3 merged ac8b961<br/>fix-step-1-deliverables<br/>27 tracked files"}}
  PR3 --> PR4{{"PR 4 merged 51c4a07<br/>step-4-baseline<br/>35 tracked files"}}
  PR4 --> PR5{{"PR 5 merged bfb28d0<br/>step-5-product-v1<br/>46 tracked files"}}
  PR5 --> PR6{{"PR 6 merged 631e6ec<br/>step-6-testing"}}
  PR6 --> MAIN["main (HEAD)<br/>49 tracked files"]

  subgraph REM["Remote branches not merged into main"]
    ENH["origin/enhance-step-2-notebook<br/>7431611"]
    S3X["origin/step-3-ann-model<br/>extra README commits 7f4b608, 97e0384"]
  end

  classDef merge fill:#EEEDFE,stroke:#534AB7,color:#3C3489
  classDef main fill:#E1F5EE,stroke:#0F6E56,color:#085041
  classDef side fill:#F1EFE8,stroke:#5F5E5A,color:#444441

  class PR1,PR2,PR3,PR4,PR5,PR6 merge
  class MAIN main
  class ENH,S3X side
```
