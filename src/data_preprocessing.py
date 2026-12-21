"""Reusable data-cleaning functions for retail sales and inventory data."""
import pandas as pd

SALES_NUMERIC = ["Qty Sold", "Sales Amount", "Cogs", "Number of Transactions"]
INVENTORY_NUMERIC = [
    "Qty on hand", "Stocks Selling Amount", "Cost of Stocks",
    "Stock Unit Selling Price", "Stock Unit Cost Price"
]


def _require_columns(df, columns, dataset_name):
    missing = [column for column in columns if column not in df.columns]
    if missing:
        raise ValueError(f"{dataset_name} is missing required columns: {missing}")


def clean_sales_data(sales):
    df = sales.copy()
    _require_columns(df, ["Transaction Date", "Product No", "Qty Sold"], "Sales data")
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"], errors="coerce")
    for col in SALES_NUMERIC:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    text_cols = df.select_dtypes(include="object").columns
    for col in text_cols:
        df[col] = df[col].str.strip()
    df = df.drop_duplicates().copy()
    return df


def clean_inventory_data(inventory):
    df = inventory.copy()
    _require_columns(
        df, ["Start Date", "End Date", "Product No", "Store", "Qty on hand"],
        "Inventory data"
    )
    for col in ["Start Date", "End Date"]:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    for col in INVENTORY_NUMERIC:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    text_cols = df.select_dtypes(include="object").columns
    for col in text_cols:
        df[col] = df[col].str.strip()
    df = df.drop_duplicates().copy()
    return df


def save_clean_data(sales, inventory, processed_dir):
    from pathlib import Path
    processed_dir = Path(processed_dir)
    processed_dir.mkdir(parents=True, exist_ok=True)
    sales.to_csv(processed_dir / "clean_sales.csv", index=False)
    inventory.to_csv(processed_dir / "clean_inventory.csv", index=False)
