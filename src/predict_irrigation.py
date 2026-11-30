from pathlib import Path
import math
import pickle
import pandas as pd

FEATURES = [
    "Soil_Type",
    "Soil_pH",
    "Soil_Moisture",
    "Organic_Carbon",
    "Electrical_Conductivity",
    "Temperature_C",
    "Humidity",
    "Rainfall_mm",
    "Sunlight_Hours",
    "Wind_Speed_kmh",
    "Crop_Type",
    "Crop_Growth_Stage",
    "Season",
    "Irrigation_Type",
    "Water_Source",
    "Field_Area_hectare",
    "Mulching_Used",
    "Previous_Irrigation_mm",
    "Region",
]

NUMERIC_FEATURES = {
    "Soil_pH",
    "Soil_Moisture",
    "Organic_Carbon",
    "Electrical_Conductivity",
    "Temperature_C",
    "Humidity",
    "Rainfall_mm",
    "Sunlight_Hours",
    "Wind_Speed_kmh",
    "Field_Area_hectare",
    "Previous_Irrigation_mm",
}

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "ann_smart_irrigation.pkl"


def validate_inputs(values: dict) -> dict:
    clean = {}
    for name in FEATURES:
        raw = values.get(name)
        if raw is None or str(raw).strip() == "":
            raise ValueError(f"{name}: enter a value.")

        if name in NUMERIC_FEATURES:
            try:
                number = float(raw)
            except (ValueError, TypeError) as error:
                raise ValueError(f"{name}: enter a number.") from error

            if not math.isfinite(number):
                raise ValueError(f"{name}: use a finite number.")
            if name == "Soil_pH" and not (0.0 <= number <= 14.0):
                raise ValueError("Soil_pH: use a value between 0 and 14.")
            if name == "Soil_Moisture" and not (0.0 <= number <= 100.0):
                raise ValueError("Soil_Moisture: use a value between 0% and 100%.")
            if name == "Humidity" and not (0.0 <= number <= 100.0):
                raise ValueError("Humidity: use a value between 0% and 100%.")
            if number < 0:
                raise ValueError(f"{name}: negative values are invalid.")

            clean[name] = number
        else:
            clean[name] = str(raw).strip()

    return clean


def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Saved model missing at {MODEL_PATH}. Restore Step 3 model first."
        )
    with MODEL_PATH.open("rb") as source:
        return pickle.load(source)


def predict_irrigation(model, values: dict) -> dict:
    clean = validate_inputs(values)
    cols = list(getattr(model, "feature_names_in_", FEATURES))
    frame = pd.DataFrame([[clean[c] for c in cols]], columns=cols)

    prediction = str(model.predict(frame)[0])

    recommendations = {
        "Low": "Soil moisture is sufficient or rainfall compensates. No immediate irrigation required.",
        "Medium": "Moderate moisture deficit detected. Scheduled or partial irrigation recommended.",
        "High": "Severe moisture deficit with low rainfall. Immediate irrigation required.",
    }

    return {
        "predicted_class": prediction,
        "recommendation": recommendations.get(prediction, "Check field conditions."),
        "notice": "Educational decision-support prediction for SC07 Smart Irrigation System.",
        **clean,
    }