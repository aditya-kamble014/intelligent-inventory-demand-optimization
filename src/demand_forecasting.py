"""Product-level daily demand forecasting and model evaluation."""
import warnings
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.arima.model import ARIMA

warnings.filterwarnings("ignore")


def build_daily_demand(sales):
    required = ["Transaction Date", "Product No", "Qty Sold"]
    missing = [c for c in required if c not in sales.columns]
    if missing:
        raise ValueError(f"Sales data missing columns: {missing}")

    data = sales.copy()
    data["Transaction Date"] = pd.to_datetime(data["Transaction Date"], errors="coerce")
    data["Qty Sold"] = pd.to_numeric(data["Qty Sold"], errors="coerce")
    data = data.dropna(subset=["Transaction Date", "Product No", "Qty Sold"])
    data = data[data["Qty Sold"] > 0]

    daily = (data.groupby(["Transaction Date", "Product No"])["Qty Sold"]
             .sum().reset_index()
             .rename(columns={"Qty Sold": "Demand"}))
    return daily


def select_top_products(daily_demand, n_products=5):
    return (daily_demand.groupby("Product No")["Demand"]
            .sum().nlargest(n_products).index.tolist())


def create_demand_series(daily_demand, products):
    series_map = {}
    for product in products:
        product_data = daily_demand[daily_demand["Product No"] == product]
        if product_data.empty:
            continue
        series = (product_data.set_index("Transaction Date")["Demand"]
                  .sort_index().asfreq("D", fill_value=0).astype(float))
        series_map[product] = series
    return series_map


def evaluate_forecast(actual, predicted):
    actual = np.asarray(actual, dtype=float)
    predicted = np.maximum(np.asarray(predicted, dtype=float), 0)
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    denominator = np.sum(np.abs(actual))
    wape = np.sum(np.abs(actual - predicted)) / denominator * 100 if denominator > 0 else np.nan
    return float(mae), float(rmse), float(wape)


def _forecast_candidates(train, horizon):
    candidates = {}

    history = list(train.values)
    moving = []
    for _ in range(horizon):
        pred = float(np.mean(history[-7:]))
        moving.append(pred)
        history.append(pred)
    candidates["Moving Average"] = np.asarray(moving)

    try:
        fit = ExponentialSmoothing(
            train, trend="add", damped_trend=True, seasonal="add",
            seasonal_periods=7, initialization_method="estimated"
        ).fit(optimized=True)
        candidates["Exponential Smoothing"] = fit.forecast(horizon).to_numpy()
    except Exception:
        pass

    try:
        fit = ARIMA(
            train, order=(1, 0, 1), enforce_stationarity=False,
            enforce_invertibility=False
        ).fit()
        candidates["ARIMA"] = fit.forecast(steps=horizon).to_numpy()
    except Exception:
        pass

    candidates["Seasonal Naive"] = np.resize(train.iloc[-7:].to_numpy(), horizon)
    return candidates


def compare_models(series_map, train_fraction=0.8):
    rows, predictions = [], {}
    for product, series in series_map.items():
        split = int(len(series) * train_fraction)
        train, test = series.iloc[:split], series.iloc[split:]
        if len(train) < 21 or len(test) == 0:
            continue

        product_predictions = _forecast_candidates(train, len(test))
        predictions[product] = product_predictions
        for model_name, pred in product_predictions.items():
            mae, rmse, wape = evaluate_forecast(test.to_numpy(), pred)
            rows.append({
                "Product": product, "Model": model_name,
                "MAE": mae, "RMSE": rmse, "WAPE (%)": wape
            })

    comparison = pd.DataFrame(rows)
    if comparison.empty:
        raise ValueError("No products had sufficient history for model evaluation.")
    best = (comparison.sort_values("MAE")
            .groupby("Product", as_index=False).first())
    return comparison, best, predictions


def forecast_future(series_map, best_models, forecast_days=30):
    rows = []
    best_lookup = dict(zip(best_models["Product"], best_models["Model"]))

    for product, series in series_map.items():
        model_name = best_lookup.get(product)
        if model_name is None:
            continue
        candidates = _forecast_candidates(series, forecast_days)
        if model_name not in candidates:
            # If the selected advanced model fails on a full refit, use the
            # available candidate with the lowest validation MAE.
            model_name = "Moving Average" if "Moving Average" in candidates else next(iter(candidates))
        predictions = np.maximum(candidates[model_name], 0)
        dates = pd.date_range(series.index[-1] + pd.Timedelta(days=1),
                              periods=forecast_days, freq="D")
        for date, demand in zip(dates, predictions):
            rows.append({
                "Product No": product,
                "Forecast Date": date,
                "Predicted Demand": float(demand),
                "Selected Model": model_name
            })

    return pd.DataFrame(rows)


def summarize_future_demand(forecast_df):
    summary = (forecast_df.groupby("Product No")
               .agg(
                   Total_Forecast_Demand=("Predicted Demand", "sum"),
                   Average_Daily_Demand=("Predicted Demand", "mean"),
                   Maximum_Daily_Demand=("Predicted Demand", "max")
               ).reset_index())
    for col in ["Total_Forecast_Demand", "Average_Daily_Demand", "Maximum_Daily_Demand"]:
        summary[col] = summary[col].round(2)
    return summary
