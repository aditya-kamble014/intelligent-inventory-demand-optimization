"""Basic output-integrity tests for the pipeline artifacts."""
from pathlib import Path
import pandas as pd

BASE_PATH = Path(__file__).resolve().parents[1]
OUTPUT_PATH = BASE_PATH / "outputs"

EXPECTED_FILES = {
    "Forecast": "future_demand_forecast.csv",
    "Inventory": "demand_vs_stock_analysis.csv",
    "Reorder": "reorder_recommendations.csv",
    "EOQ": "eoq_optimization.csv",
    "Model Comparison": "forecast_model_comparison.csv",
    "Best Models": "best_forecasting_models.csv",
}


def test_output_files_exist_and_have_records():
    for filename in EXPECTED_FILES.values():
        path = OUTPUT_PATH / filename
        assert path.exists(), f"Missing output file: {filename}"
        frame = pd.read_csv(path)
        assert not frame.empty, f"Output file is empty: {filename}"
        assert frame.isnull().sum().sum() == 0, f"Missing values in: {filename}"


def test_forecast_values_are_non_negative():
    frame = pd.read_csv(OUTPUT_PATH / EXPECTED_FILES["Forecast"])
    assert (frame["Predicted Demand"] >= 0).all()


def test_reorder_quantities_are_non_negative_integers():
    frame = pd.read_csv(OUTPUT_PATH / EXPECTED_FILES["Reorder"])
    values = frame["Recommended Order Quantity"]
    assert (values >= 0).all()
    assert (values == values.astype(int)).all()


def test_eoq_values_are_non_negative():
    frame = pd.read_csv(OUTPUT_PATH / EXPECTED_FILES["EOQ"])
    assert (frame["EOQ"] >= 0).all()


if __name__ == "__main__":
    import pytest
    raise SystemExit(pytest.main([__file__, "-q"]))
