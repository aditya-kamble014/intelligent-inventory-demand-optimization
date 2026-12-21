# Intelligent Inventory & Demand Optimization System

An advanced Python and SQL-based decision-support system for demand forecasting and inventory optimization.

## Project Overview

This project analyzes historical retail sales and inventory data to forecast future product demand, identify potential stock shortages, and generate data-driven replenishment recommendations.

It combines statistical forecasting, SQL-based data analysis, and inventory optimization techniques to support better inventory planning.

## Problem Statement

Retail businesses may experience stockouts or excess inventory due to inaccurate demand estimation and inefficient replenishment planning. This system aims to address these challenges using historical sales data, forecasting models, and inventory optimization methods.

## Key Features

- Retail sales and inventory data processing
- Exploratory data analysis
- SQL-based business analysis using SQLite
- Demand forecasting using multiple statistical models
- Forecast model evaluation using MAE, RMSE and WAPE
- Future demand prediction for 30 days
- Inventory availability and stock-gap analysis
- Safety stock and reorder point calculation
- Automated reorder recommendations
- Economic Order Quantity (EOQ) optimization
- Automated system testing

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Statsmodels
- SQLite
- Jupyter Notebook / Google Colab
- Pytest

## Dataset

**Source:** Mendeley Data – Retail Transactions and Stocks Data

https://data.mendeley.com/datasets/27x8mjm8k4/1

The dataset contains historical retail sales transactions and inventory records.

## Project Workflow

1. Data loading and understanding
2. Data cleaning and preprocessing
3. Exploratory data analysis
4. SQLite database creation
5. SQL-based analysis
6. Demand forecasting
7. Forecast model evaluation and selection
8. Future demand prediction
9. Inventory and stock-gap analysis
10. Reorder recommendation generation
11. EOQ optimization
12. Final system testing

## Demand Forecasting

The system evaluates multiple forecasting approaches:

- Moving Average
- Exponential Smoothing
- ARIMA
- Seasonal Naive

Models are compared using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Weighted Absolute Percentage Error (WAPE)

The best-performing model is selected based on MAE for each selected product.

The system generates a 30-day demand forecast for five selected products.

## Inventory Optimization

The system calculates:

- Safety Stock
- Reorder Point (ROP)
- Target Stock
- Recommended Order Quantity
- Economic Order Quantity (EOQ)

### Assumptions

- Lead time: 7 days
- Approximate service level: 95% (Z = 1.65)
- Ordering cost: ₹200 per order
- Holding cost: ₹50 per unit per year

These are configurable prototype assumptions, not live supplier or business costs.

The reorder recommendation uses a 30-day forecast-demand target plus safety stock. The Reorder Point is calculated separately as a lead-time replenishment trigger metric.

## Results

| Metric | Result |
|---|---:|
| Products Forecasted | 5 |
| Forecast Records | 150 |
| Inventory Analysis Records | 5 |
| Reorder Recommendation Records | 5 |
| Forecast Model Comparison Records | 20 |
| Best Model Records | 5 |
| Products Requiring Reorder | 1 |
| Products Not Requiring Reorder | 4 |
| Total Recommended Order Quantity | 24 units |
| Products Optimized Using EOQ | 5 |

## Testing

Automated tests were executed using Pytest.

- Output file validation: Passed
- Non-negative forecast validation: Passed
- Reorder quantity validation: Passed
- EOQ value validation: Passed

**Result: 4 out of 4 automated tests passed.**

## Project Structure

```text
Intelligent_Inventory_Project/
├── data/
│   ├── raw/
│   └── processed/
├── outputs/
├── notebooks/
├── src/
│   ├── data_loader.py
│   ├── data_preprocessing.py
│   ├── demand_forecasting.py
│   ├── inventory_analysis.py
│   ├── inventory_optimization.py
│   └── main.py
├── sql/
│   └── analysis_queries.sql
├── docs/
│   └── methodology.md
├── tests/
│   └── test_system.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Execution

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Intelligent_Inventory_Project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the dataset from the Mendeley Data source and place the required CSV files in `data/raw/`.

Run the pipeline from the project root:

```bash
python -m src.main
```

Run automated tests:

```bash
python -m pytest tests/test_system.py -v
```

## Limitations

- The prototype analyzes the selected top five products.
- Demand and inventory are aggregated at product level.
- Forecasts are based on historical dataset observations.
- Lead time, service level, ordering cost, and holding cost are configurable assumptions.
- The system does not currently connect to live inventory systems.

## Future Scope

- Product and store-level forecasting
- Automated inventory data integration
- Advanced forecasting models
- Dynamic supplier lead-time estimation
- Multi-store inventory optimization
- Automated purchase order generation
- Production-ready decision-support application

## Project Status

Core implementation, modularization, pipeline execution, and automated testing completed.

## Author

B.Sc. Artificial Intelligence and Data Analytics
