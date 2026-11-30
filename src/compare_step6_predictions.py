"""Compare the SC07 reference CSV with the normal-case Streamlit UI download."""
import argparse
import csv
from math import isclose
from pathlib import Path
from predict_irrigation import FEATURES, NUMERIC_FEATURES, ROOT

REPORT_DIR = ROOT / "data" / "reports"


def read_prediction(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    if len(rows) != 1:
        raise ValueError(f"{path.name}: expected exactly one prediction row.")
    row = rows[0]
    for field in [*FEATURES, "predicted_class", "recommendation"]:
        if not row.get(field):
            raise ValueError(f"{path.name}: missing value for {field}.")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "reference",
        type=Path,
        nargs="?",
        default=REPORT_DIR / "step5_ui_reference_prediction.csv",
    )
    parser.add_argument(
        "app_download",
        type=Path,
        nargs="?",
        default=REPORT_DIR / "step6_ui_prediction.csv",
    )
    args = parser.parse_args()

    try:
        reference = read_prediction(args.reference)
        app = read_prediction(args.app_download)
        differences = []
        for name in FEATURES:
            if name in NUMERIC_FEATURES:
                if not isclose(
                    float(reference[name]),
                    float(app[name]),
                    rel_tol=1e-9,
                    abs_tol=1e-9,
                ):
                    differences.append(name)
            else:
                if reference[name].strip() != app[name].strip():
                    differences.append(name)

        for name in ("predicted_class", "recommendation"):
            if reference[name].strip() != app[name].strip():
                differences.append(name)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"FAIL: {error}\n")

    if differences:
        parser.exit(1, f"FAIL: Different values in {', '.join(differences)}.\n")

    print("PASS: All 19 inputs, the predicted class, and recommendation match.")
    print(f"Class: {app['predicted_class']} — {app['recommendation']}")


if __name__ == "__main__":
    main()