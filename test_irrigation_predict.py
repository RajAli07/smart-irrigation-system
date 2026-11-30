"""
SC07 Product V1 Unit Tests
Verifies input validation rules for soil and weather parameters.
"""

import unittest
from src.predict_irrigation import FEATURES, validate_inputs

class IrrigationValidationTests(unittest.TestCase):
    def setUp(self):
        self.values = {name: "1.0" for name in FEATURES}
        self.values["Soil_pH"] = "7.0"
        self.values["Soil_Moisture"] = "30.0"
        self.values["Soil_Type"] = "Loamy"
        self.values["Crop_Type"] = "Wheat"
        self.values["Crop_Growth_Stage"] = "Vegetative"
        self.values["Season"] = "Rabi"
        self.values["Irrigation_Type"] = "Drip"
        self.values["Water_Source"] = "Groundwater"
        self.values["Mulching_Used"] = "Yes"
        self.values["Region"] = "North"

    def test_normal_input(self):
        cleaned = validate_inputs(self.values)
        self.assertEqual(cleaned["Soil_pH"], 7.0)
        self.assertEqual(cleaned["Soil_Moisture"], 30.0)

    def test_ph_boundaries(self):
        for val in ("0.0", "14.0"):
            self.values["Soil_pH"] = val
            cleaned = validate_inputs(self.values)
            self.assertEqual(cleaned["Soil_pH"], float(val))

    def test_invalid_ph(self):
        for val in ("-0.1", "14.1", "abc", "", "nan", "inf"):
            self.values["Soil_pH"] = val
            with self.assertRaises(ValueError):
                validate_inputs(self.values)

    def test_moisture_range(self):
        self.values["Soil_Moisture"] = "105.0"
        with self.assertRaises(ValueError):
            validate_inputs(self.values)

    def test_missing_feature(self):
        self.values.pop("Rainfall_mm")
        with self.assertRaises(ValueError):
            validate_inputs(self.values)

if __name__ == "__main__":
    unittest.main()