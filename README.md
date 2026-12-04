# SC07 · Smart Irrigation System

An educational soft-computing capstone project developed at **Galgotias University** (Soft Computing course R1UC549B). The system uses an Artificial Neural Network (ANN) classifier to predict irrigation priority (`Low`, `Medium`, `High`) based on 19 soil, weather, and agronomic features.

## Approved Team Roster
- **Raj Ali** (Team Lead & Primary Developer)
- **Sahitya**
- **Swati**
- **Nisha**
- **Aditya Kumar**

---

## Quick Start (Local Setup)

### 1. Prerequisites & Environment
Ensure **Python 3.10+** is installed on your machine. Clone the repository and set up a virtual environment:

    git clone https://github.com/RajAli07/smart-irrigation-system.git
    cd smart-irrigation-system
    python -m venv .venv

**Activate the virtual environment:**
- **Mac / Linux:** `source .venv/bin/activate`
- **Windows PowerShell:** `.venv\Scripts\Activate.ps1`

### 2. Install Dependencies
    python -m pip install --upgrade pip
    python -m pip install -r requirements-product-v1.txt

### 3. Launch the Application
Run the interactive Streamlit web interface locally:

    python -m streamlit run app.py

Open your browser and navigate to: `http://localhost:8501`

---

## Testing & Verification

### Run Unit Tests
    python -m unittest -v test_irrigation_predict

*(All 5 input validation unit tests should pass with `OK`)*

### Run Baseline Comparison
    python src/compare_baseline.py

---

## Project Structure
- `app.py` — Streamlit product interface
- `src/` — Data preparation, prediction engine, and evaluation scripts
- `models/` — Saved ANN model (`ann_smart_irrigation.pkl`)
- `data/` — Processed CSV splits (`train.csv`, `validation.csv`, `test.csv`) and evaluation reports
- `docs/` — Milestone documentation (`STEP-1.md` through `STEP-7.md`)
- `report/` — Comprehensive final project report (`final_report.md`)
- `tests/` — Automated test suites

## Educational Disclaimer
This software is an academic capstone prototype. Recommendations are qualitative decision-support priorities and do not replace professional agronomist advice or calibrated soil-moisture hardware control systems.
