# Project Methodology

## 1. Data Processing
Retail sales and inventory datasets were loaded, inspected,
cleaned and stored as processed CSV files.

## 2. SQL Integration
SQLite was used to store sales and inventory data.
SQL queries were used for sales and inventory analysis.

## 3. Demand Forecasting
Historical daily product demand was analyzed.
Moving Average, Exponential Smoothing, ARIMA and
Seasonal Naive forecasting approaches were compared.

Evaluation metrics:
- MAE
- RMSE
- WAPE

The best model was selected based on MAE.

## 4. Inventory Analysis
Forecast demand was compared with available stock.
Stock gap was calculated as:

Available Stock - Total Forecast Demand

A negative value indicates a potential shortage.

## 5. Inventory Optimization
The system calculated:
- Safety Stock
- Reorder Point
- Target Stock
- Recommended Order Quantity
- Economic Order Quantity

## 6. Assumptions
- Lead time: 7 days
- Service level: approximately 95%
- Z-score: 1.65
- Ordering cost: Rs. 200 per order
- Holding cost: Rs. 50 per unit per year

## 7. Current Scope
The prototype analyzes five selected products.
Demand and stock are aggregated at product level.

## 8. Limitations
- Historical dataset-based forecasts, not live forecasts.
- No live supplier or inventory integration.
- Lead time and cost parameters are assumed.
- Store-level inventory optimization is not implemented.

## 9. Validation
All six final output files were verified.
All output datasets contained records and zero missing values.
EOQ validation checks passed for all five selected products.
