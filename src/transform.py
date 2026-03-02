import argparse
import sqlite3
from pathlib import Path

import pandas as pd


def transform_raw_to_clean(db_path: Path) -> int:
    with sqlite3.connect(db_path) as conn:
        raw_df = pd.read_sql_query("SELECT * FROM raw_orders", conn)

        clean_df = raw_df.copy()
        clean_df["order_date"] = pd.to_datetime(clean_df["order_date"], errors="coerce")
        clean_df["amount"] = pd.to_numeric(clean_df["amount"], errors="coerce")

        clean_df = clean_df.dropna(subset=["order_id", "order_date", "customer_id", "category", "amount"])
        clean_df = clean_df[clean_df["amount"] >= 0].copy()
        clean_df["order_date"] = clean_df["order_date"].dt.date.astype(str)

        conn.execute("DROP TABLE IF EXISTS orders_clean")
        clean_df.to_sql("orders_clean", conn, if_exists="replace", index=False)

    return len(clean_df)


def main() -> None:
    parser = argparse.ArgumentParser(description="Transform raw_orders into orders_clean.")
    parser.add_argument("--db", default="data/mvp.db", help="Path to SQLite database.")
    args = parser.parse_args()

    rows = transform_raw_to_clean(Path(args.db))
    print(f"Transformed {rows} rows into orders_clean table.")


if __name__ == "__main__":
    main()
