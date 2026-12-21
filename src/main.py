"""Run the complete Intelligent Inventory & Demand Optimization pipeline."""
from pathlib import Path
import pandas as pd

try:
    from .data_loader import load_raw_data, save_to_sqlite
    from .data_preprocessing import clean_sales_data, clean_inventory_data, save_clean_data
    from .demand_forecasting import (
        build_daily_demand, select_top_products, create_demand_series,
        compare_models, forecast_future, summarize_future_demand
    )
    from .inventory_analysis import analyze_inventory
    from .inventory_optimization import calculate_reorder_recommendations, calculate_eoq
except ImportError:  # supports running as: python src/main.py
    from data_loader import load_raw_data, save_to_sqlite
    from data_preprocessing import clean_sales_data, clean_inventory_data, save_clean_data
    from demand_forecasting import (
        build_daily_demand, select_top_products, create_demand_series,
        compare_models, forecast_future, summarize_future_demand
    )
    from inventory_analysis import analyze_inventory
    from inventory_optimization import calculate_reorder_recommendations, calculate_eoq


def run_pipeline(base_path=None, n_products=5, forecast_days=30):
    base_path = Path(base_path) if base_path else Path(__file__).resolve().parents[1]
    output_dir = base_path / "outputs"
    processed_dir = base_path / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    sales_raw, inventory_raw = load_raw_data(base_path)
    sales = clean_sales_data(sales_raw)
    inventory = clean_inventory_data(inventory_raw)
    save_clean_data(sales, inventory, processed_dir)
    save_to_sqlite(sales, inventory, base_path / "inventory_database.db")

    daily = build_daily_demand(sales)
    products = select_top_products(daily, n_products=n_products)
    demand_series = create_demand_series(daily, products)

    comparison, best_models, _ = compare_models(demand_series)
    future_forecast = forecast_future(demand_series, best_models, forecast_days)
    demand_summary = summarize_future_demand(future_forecast)
    inventory_result = analyze_inventory(demand_summary, inventory)
    reorder_result = calculate_reorder_recommendations(
        inventory_result, demand_series, forecast_horizon=forecast_days
    )
    eoq_result = calculate_eoq(reorder_result)

    outputs = {
        "forecast_model_comparison.csv": comparison,
        "best_forecasting_models.csv": best_models,
        "future_demand_forecast.csv": future_forecast,
        "demand_vs_stock_analysis.csv": inventory_result,
        "reorder_recommendations.csv": reorder_result,
        "eoq_optimization.csv": eoq_result,
    }
    for filename, frame in outputs.items():
        frame.to_csv(output_dir / filename, index=False)

    print("Pipeline completed.")
    print(f"Products forecast: {len(products)}")
    print(f"Forecast records: {len(future_forecast)}")
    print(f"Products requiring reorder: {(reorder_result['Recommendation'] == 'Reorder Required').sum()}")
    print(f"Recommended units: {reorder_result['Recommended Order Quantity'].sum()}")
    return outputs


if __name__ == "__main__":
    run_pipeline()
