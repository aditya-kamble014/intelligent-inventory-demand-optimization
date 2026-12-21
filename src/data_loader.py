"""Load retail sales and inventory datasets and manage the SQLite database."""
from pathlib import Path
import sqlite3
import pandas as pd


def load_raw_data(base_path):
    base_path = Path(base_path)
    sales_path = base_path / "data" / "raw" / "retail_sales_ml_apl.csv"
    inventory_path = base_path / "data" / "raw" / "retail_inventory_ml_apl.csv"

    missing = [str(p) for p in (sales_path, inventory_path) if not p.exists()]
    if missing:
        raise FileNotFoundError("Required dataset file(s) not found: " + ", ".join(missing))

    sales = pd.read_csv(sales_path, low_memory=False)
    inventory = pd.read_csv(inventory_path, low_memory=False)
    return sales, inventory


def save_to_sqlite(sales, inventory, db_path):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        sales.to_sql("sales", conn, if_exists="replace", index=False)
        inventory.to_sql("inventory", conn, if_exists="replace", index=False)


def run_sql_query(db_path, query):
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)
