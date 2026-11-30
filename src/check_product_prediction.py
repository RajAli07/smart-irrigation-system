"""Compare script inference output with the exact same sample row in Streamlit UI."""
import pandas as pd
from predict_irrigation import FEATURES, ROOT, load_model, predict_irrigation


def main():
    sample = pd.read_csv(ROOT / "data" / "processed" / "validation.csv", nrows=1)
    values = {name: sample.iloc[0][name] for name in FEATURES}
    result = predict_irrigation(load_model(), values)

    output = ROOT / "data" / "reports" / "step5_ui_reference_prediction.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([result]).to_csv(output, index=False)

    print(pd.DataFrame([result]).to_string(index=False))
    print("Saved:", output)


if __name__ == "__main__":
    main()