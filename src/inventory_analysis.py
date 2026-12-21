"""Inventory snapshot and forecast-versus-stock analysis."""
import numpy as np
import pandas as pd


def latest_product_stock(inventory):
    required = ["End Date", "Product No", "Store", "Qty on hand"]
    missing = [c for c in required if c not in inventory.columns]
    if missing:
        raise ValueError(f"Inventory data missing columns: {missing}")

    data = inventory.copy()
    data["End Date"] = pd.to_datetime(data["End Date"], errors="coerce")
    data["Qty on hand"] = pd.to_numeric(data["Qty on hand"], errors="coerce").fillna(0)
    data = data.dropna(subset=["End Date", "Product No", "Store"])
    if data.empty:
        return pd.DataFrame(columns=["Product No", "Available_Stock"])

    latest_dates = data.groupby(["Product No", "Store"])["End Date"].transform("max")
    latest = data[data["End Date"] == latest_dates]
    stock = (latest.groupby("Product No")
             .agg(Available_Stock=("Qty on hand", "sum"))
             .reset_index())
    return stock


def analyze_inventory(future_demand_summary, inventory):
    stock = latest_product_stock(inventory)
    result = future_demand_summary.merge(stock, on="Product No", how="left")
    result["Available_Stock"] = result["Available_Stock"].fillna(0)
    result["Stock_Gap"] = result["Available_Stock"] - result["Total_Forecast_Demand"]
    result["Calculated_Shortage"] = (
        result["Total_Forecast_Demand"] - result["Available_Stock"]
    ).clip(lower=0)
    result["Calculated_Surplus"] = (
        result["Available_Stock"] - result["Total_Forecast_Demand"]
    ).clip(lower=0)
    result["Potential_Shortage"] = np.where(
        result["Calculated_Shortage"] > 0, "Potential Shortage", "Stock Available"
    )
    return result
