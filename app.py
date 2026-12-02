import pandas as pd
import streamlit as st
from src.predict_irrigation import FEATURES, ROOT, load_model, predict_irrigation

st.set_page_config(
    page_title="SC07 · Smart Irrigation Advisor",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Custom CSS for crisp, minimal utilitarian telemetry dashboard
st.markdown(
    """
    <style>
    .block-container {
        max-width: 1080px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    .header-box {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        border: 1px solid #334155;
        border-left: 5px solid #10B981;
        border-radius: 10px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.2rem;
    }
    .header-tag {
        color: #10B981;
        font-family: monospace;
        font-size: 0.8rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }
    .header-title {
        color: #F8FAFC;
        font-size: 1.75rem;
        font-weight: 700;
        margin: 0;
    }
    .header-sub {
        color: #94A3B8;
        font-size: 0.92rem;
        margin-top: 0.35rem;
    }
    .section-label {
        color: #10B981;
        font-family: monospace;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        border-bottom: 1px solid #1E293B;
        padding-bottom: 0.35rem;
        margin-top: 0.8rem;
        margin-bottom: 0.8rem;
    }
    .result-card {
        border-radius: 10px;
        padding: 1.3rem 1.5rem;
        margin-top: 1rem;
        margin-bottom: 1rem;
        border: 1px solid #334155;
    }
    .result-low {
        background-color: rgba(16, 185, 129, 0.12);
        border-left: 6px solid #10B981;
    }
    .result-medium {
        background-color: rgba(245, 158, 11, 0.12);
        border-left: 6px solid #F59E0B;
    }
    .result-high {
        background-color: rgba(239, 68, 68, 0.14);
        border-left: 6px solid #EF4444;
    }
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #10B981;
        color: #052E16;
        font-weight: 700;
        border: none;
        padding: 0.6rem 1.4rem;
        border-radius: 6px;
        width: 100%;
    }
    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #059669;
        color: #FFFFFF;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def cached_model():
    return load_model()


@st.cache_data
def load_dropdown_options() -> dict[str, list[str]]:
    fallbacks = {
        "Soil_Type": ["Clay", "Loamy", "Sandy", "Silt"],
        "Crop_Type": ["Cotton", "Maize", "Rice", "Sugarcane", "Wheat"],
        "Crop_Growth_Stage": ["Flowering", "Harvest", "Sowing", "Vegetative"],
        "Season": ["Kharif", "Rabi", "Zaid"],
        "Irrigation_Type": ["Drip", "Flood", "Manual", "Sprinkler"],
        "Water_Source": ["Canal", "Groundwater", "Rainwater", "River"],
        "Mulching_Used": ["No", "Yes"],
        "Region": ["Central", "East", "North", "South", "West"],
    }
    train_csv = ROOT / "data" / "processed" / "train.csv"
    if train_csv.is_file():
        df = pd.read_csv(train_csv)
        for col in fallbacks:
            if col in df.columns:
                fallbacks[col] = sorted(df[col].dropna().astype(str).unique().tolist())
    return fallbacks


try:
    model = cached_model()
except Exception as error:
    st.error(f"Failed to load saved ANN model: {error}")
    st.info("Ensure `models/ann_smart_irrigation.pkl` exists from Step 3.")
    st.stop()

OPTIONS = load_dropdown_options()

DEFAULTS = {
    "Soil_Type": OPTIONS["Soil_Type"][0],
    "Soil_pH": "6.8",
    "Soil_Moisture": "24.5",
    "Organic_Carbon": "0.85",
    "Electrical_Conductivity": "1.10",
    "Temperature_C": "30.0",
    "Humidity": "55.0",
    "Rainfall_mm": "420.0",
    "Sunlight_Hours": "8.5",
    "Wind_Speed_kmh": "10.0",
    "Crop_Type": OPTIONS["Crop_Type"][0],
    "Crop_Growth_Stage": OPTIONS["Crop_Growth_Stage"][0],
    "Season": OPTIONS["Season"][0],
    "Irrigation_Type": OPTIONS["Irrigation_Type"][0],
    "Water_Source": OPTIONS["Water_Source"][0],
    "Field_Area_hectare": "2.5",
    "Mulching_Used": OPTIONS["Mulching_Used"][0],
    "Previous_Irrigation_mm": "25.0",
    "Region": OPTIONS["Region"][0],
}

for name in FEATURES:
    if name not in st.session_state:
        st.session_state[name] = DEFAULTS[name]

# Header Banner
st.markdown(
    """
    <div class="header-box">
        <div class="header-tag">SC07 · Soft Computing Decision-Support System · Product V1</div>
        <h1 class="header-title">Smart Irrigation Advisor</h1>
        <div class="header-sub">
            Multi-layer Perceptron (ANN) inference engine evaluating 19 soil, meteorological, and agronomic parameters.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Quick Action Bar (Presets for live testing & demo)
st.caption("Quick Presets (populate realistic scenarios with one click):")
p_col1, p_col2, p_col3 = st.columns(3)

with p_col1:
    if st.button("Load Validation Sample #1", use_container_width=True):
        try:
            sample = pd.read_csv(ROOT / "data" / "processed" / "validation.csv", nrows=1)
            for name in FEATURES:
                val = str(sample.iloc[0][name])
                if name in OPTIONS and val not in OPTIONS[name]:
                    OPTIONS[name].append(val)
                st.session_state[name] = val
            st.rerun()
        except Exception as error:
            st.error(f"Could not load sample: {error}")

with p_col2:
    if st.button("Preset: Arid Stress (High Need)", use_container_width=True):
        st.session_state.update(
            {
                "Soil_Type": "Sandy" if "Sandy" in OPTIONS["Soil_Type"] else OPTIONS["Soil_Type"][0],
                "Soil_pH": "7.4",
                "Soil_Moisture": "12.0",
                "Organic_Carbon": "0.42",
                "Electrical_Conductivity": "1.65",
                "Temperature_C": "41.5",
                "Humidity": "22.0",
                "Rainfall_mm": "110.0",
                "Sunlight_Hours": "11.2",
                "Wind_Speed_kmh": "18.5",
                "Crop_Type": "Cotton" if "Cotton" in OPTIONS["Crop_Type"] else OPTIONS["Crop_Type"][0],
                "Crop_Growth_Stage": "Flowering" if "Flowering" in OPTIONS["Crop_Growth_Stage"] else OPTIONS["Crop_Growth_Stage"][0],
                "Season": "Zaid" if "Zaid" in OPTIONS["Season"] else OPTIONS["Season"][0],
                "Irrigation_Type": "Drip" if "Drip" in OPTIONS["Irrigation_Type"] else OPTIONS["Irrigation_Type"][0],
                "Water_Source": "Groundwater" if "Groundwater" in OPTIONS["Water_Source"] else OPTIONS["Water_Source"][0],
                "Field_Area_hectare": "4.0",
                "Mulching_Used": "No",
                "Previous_Irrigation_mm": "10.0",
                "Region": "West" if "West" in OPTIONS["Region"] else OPTIONS["Region"][0],
            }
        )
        st.rerun()

with p_col3:
    if st.button("Preset: Monsoon Surplus (Low Need)", use_container_width=True):
        st.session_state.update(
            {
                "Soil_Type": "Clay" if "Clay" in OPTIONS["Soil_Type"] else OPTIONS["Soil_Type"][0],
                "Soil_pH": "6.5",
                "Soil_Moisture": "52.0",
                "Organic_Carbon": "1.15",
                "Electrical_Conductivity": "0.75",
                "Temperature_C": "24.0",
                "Humidity": "84.0",
                "Rainfall_mm": "1650.0",
                "Sunlight_Hours": "5.5",
                "Wind_Speed_kmh": "8.0",
                "Crop_Type": "Rice" if "Rice" in OPTIONS["Crop_Type"] else OPTIONS["Crop_Type"][0],
                "Crop_Growth_Stage": "Harvest" if "Harvest" in OPTIONS["Crop_Growth_Stage"] else OPTIONS["Crop_Growth_Stage"][0],
                "Season": "Kharif" if "Kharif" in OPTIONS["Season"] else OPTIONS["Season"][0],
                "Irrigation_Type": "Flood" if "Flood" in OPTIONS["Irrigation_Type"] else OPTIONS["Irrigation_Type"][0],
                "Water_Source": "Rainwater" if "Rainwater" in OPTIONS["Water_Source"] else OPTIONS["Water_Source"][0],
                "Field_Area_hectare": "3.0",
                "Mulching_Used": "Yes",
                "Previous_Irrigation_mm": "65.0",
                "Region": "East" if "East" in OPTIONS["Region"] else OPTIONS["Region"][0],
            }
        )
        st.rerun()

# Main Input Form grouped into 3 clean domain sections
with st.form("irrigation_form"):
    values = {}

    st.markdown('<div class="section-label">01 · Soil Profile & Chemistry</div>', unsafe_allow_html=True)
    s1, s2, s3, s4, s5 = st.columns(5)
    with s1:
        values["Soil_Type"] = st.selectbox("Soil Type", OPTIONS["Soil_Type"], key="Soil_Type")
    with s2:
        values["Soil_pH"] = st.text_input("Soil pH (0–14)", key="Soil_pH")
    with s3:
        values["Soil_Moisture"] = st.text_input("Moisture (%)", key="Soil_Moisture")
    with s4:
        values["Organic_Carbon"] = st.text_input("Organic Carbon (%)", key="Organic_Carbon")
    with s5:
        values["Electrical_Conductivity"] = st.text_input("EC (dS/m)", key="Electrical_Conductivity")

    st.markdown('<div class="section-label">02 · Meteorological Telemetry</div>', unsafe_allow_html=True)
    w1, w2, w3, w4, w5 = st.columns(5)
    with w1:
        values["Temperature_C"] = st.text_input("Temp (°C)", key="Temperature_C")
    with w2:
        values["Humidity"] = st.text_input("Humidity (%)", key="Humidity")
    with w3:
        values["Rainfall_mm"] = st.text_input("Rainfall (mm)", key="Rainfall_mm")
    with w4:
        values["Sunlight_Hours"] = st.text_input("Sunlight (hrs/day)", key="Sunlight_Hours")
    with w5:
        values["Wind_Speed_kmh"] = st.text_input("Wind (km/h)", key="Wind_Speed_kmh")

    st.markdown('<div class="section-label">03 · Crop & Field Management</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        values["Crop_Type"] = st.selectbox("Crop Type", OPTIONS["Crop_Type"], key="Crop_Type")
        values["Irrigation_Type"] = st.selectbox("Irrigation Method", OPTIONS["Irrigation_Type"], key="Irrigation_Type")
        values["Mulching_Used"] = st.selectbox("Mulching Used", OPTIONS["Mulching_Used"], key="Mulching_Used")
    with c2:
        values["Crop_Growth_Stage"] = st.selectbox("Growth Stage", OPTIONS["Crop_Growth_Stage"], key="Crop_Growth_Stage")
        values["Water_Source"] = st.selectbox("Water Source", OPTIONS["Water_Source"], key="Water_Source")
        values["Region"] = st.selectbox("Agro-Climatic Region", OPTIONS["Region"], key="Region")
    with c3:
        values["Season"] = st.selectbox("Cropping Season", OPTIONS["Season"], key="Season")
        values["Field_Area_hectare"] = st.text_input("Field Area (hectare)", key="Field_Area_hectare")
        values["Previous_Irrigation_mm"] = st.text_input("Previous Irrigation (mm)", key="Previous_Irrigation_mm")

    st.write("")
    submitted = st.form_submit_button("RUN ANN IRRIGATION PREDICTION")

if submitted:
    try:
        result = predict_irrigation(model, values)
        pred = result["predicted_class"]
        card_cls = f"result-{pred.lower()}" if pred.lower() in {"low", "medium", "high"} else "result-low"

        st.markdown(
            f"""
            <div class="result-card {card_cls}">
                <div style="font-family: monospace; font-size: 0.8rem; color: #94A3B8; text-transform: uppercase;">
                    ANN Inference Output
                </div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #F8FAFC; margin: 0.25rem 0;">
                    {pred.upper()} IRRIGATION NEED
                </div>
                <div style="font-size: 0.98rem; color: #E2E8F0;">
                    {result['recommendation']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Key Telemetry Summary Metrics
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Soil Moisture", f"{result['Soil_Moisture']:.1f} %")
        m2.metric("Rainfall", f"{result['Rainfall_mm']:.1f} mm")
        m3.metric("Temperature", f"{result['Temperature_C']:.1f} °C")
        m4.metric("Crop / Stage", f"{result['Crop_Type']} · {result['Crop_Growth_Stage']}")

        with st.expander("View Full Input-Output Record & Export CSV", expanded=False):
            output_df = pd.DataFrame([result])
            st.dataframe(output_df, use_container_width=True)
            st.download_button(
                "Download Prediction Record (CSV)",
                output_df.to_csv(index=False).encode("utf-8"),
                file_name="sc07_irrigation_prediction.csv",
                mime="text/csv",
            )

        st.caption(
            "Disclaimer: Educational decision-support prototype (Test Accuracy: 71.27%). "
            "Advisory Limit: Outputs represent qualitative priority categories only—not measured valve-duration commands (minutes) or volumetric water prescriptions (litres). Always verify with calibrated soil sensors and local agronomic guidelines."
        )
    except ValueError as error:
        st.error(f"Input Validation Error: {error}")
    except Exception as error:
        st.error(f"Inference Error: {error}")