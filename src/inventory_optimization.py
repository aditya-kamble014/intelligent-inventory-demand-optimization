"""Safety stock, reorder recommendations, and EOQ calculations."""
import numpy as np
import pandas as pd


def calculate_reorder_recommendations(
    inventory_analysis, demand_series,
    lead_time_days=7, service_level_z=1.65, forecast_horizon=30
):
    recommendations = []
    for _, row in inventory_analysis.iterrows():
        product = row["Product No"]
        if product not in demand_series:
            continue

        historical = demand_series[product].astype(float)
        avg_daily = float(historical.mean())
        demand_std = float(historical.std()) if len(historical) > 1 else 0.0
        safety_stock = service_level_z * demand_std * np.sqrt(lead_time_days)
        reorder_point = avg_daily * lead_time_days + safety_stock
        available = float(row["Available_Stock"])
        forecast_demand = float(row["Total_Forecast_Demand"])
        target_stock = forecast_demand + safety_stock

        # Final notebook logic: order enough to reach the 30-day forecast
        # coverage plus safety stock, when current stock is below that target.
        if available < target_stock:
            order_qty = max(0, int(np.ceil(target_stock - available)))
            recommendation = "Reorder Required"
        else:
            order_qty = 0
            recommendation = "No Reorder Required"

        recommendations.append({
            "Product No": product,
            "Available Stock": available,
            "Forecast Demand": round(forecast_demand, 2),
            "Average Daily Demand": round(avg_daily, 2),
            "Daily Demand Std": round(demand_std, 2),
            "Safety Stock": round(safety_stock, 2),
            "Reorder Point": round(reorder_point, 2),
            "Target Stock": round(target_stock, 2),
            "Recommended Order Quantity": order_qty,
            "Recommendation": recommendation
        })
    return pd.DataFrame(recommendations)


def calculate_eoq(
    reorder_df, ordering_cost=200, holding_cost=50, days_per_year=365
):
    if ordering_cost <= 0 or holding_cost <= 0:
        raise ValueError("Ordering cost and holding cost must be positive.")

    rows = []
    for _, row in reorder_df.iterrows():
        daily_demand = float(row["Average Daily Demand"])
        annual_demand = daily_demand * days_per_year
        if annual_demand <= 0:
            eoq_exact = 0.0
            ordering_annual = holding_annual = 0.0
        else:
            eoq_exact = np.sqrt((2 * annual_demand * ordering_cost) / holding_cost)
            ordering_annual = (annual_demand / eoq_exact) * ordering_cost
            holding_annual = (eoq_exact / 2) * holding_cost

        rows.append({
            "Product No": row["Product No"],
            "Average Daily Demand": round(daily_demand, 2),
            "Annual Demand": round(annual_demand, 2),
            "Ordering Cost": ordering_cost,
            "Holding Cost": holding_cost,
            "EOQ": int(np.ceil(eoq_exact)) if eoq_exact > 0 else 0,
            "Annual Ordering Cost": round(ordering_annual, 2),
            "Annual Holding Cost": round(holding_annual, 2),
            "Total Annual Cost": round(ordering_annual + holding_annual, 2)
        })
    return pd.DataFrame(rows)
