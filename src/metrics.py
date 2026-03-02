import argparse
import sqlite3
from pathlib import Path

import pandas as pd


def compute_kpis(db_path: Path) -> pd.DataFrame:
    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query("SELECT amount FROM orders_clean", conn)

        total_revenue = float(df["amount"].sum()) if not df.empty else 0.0
        total_orders = int(len(df))
        avg_order_value = float(total_revenue / total_orders) if total_orders > 0 else 0.0

        kpi_df = pd.DataFrame(
            [
                {"metric_name": "total_revenue", "metric_value": round(total_revenue, 2)},
                {"metric_name": "total_orders", "metric_value": total_orders},
                {"metric_name": "avg_order_value", "metric_value": round(avg_order_value, 2)},
            ]
        )

        conn.execute("DROP TABLE IF EXISTS kpi_metrics")
        kpi_df.to_sql("kpi_metrics", conn, if_exists="replace", index=False)

    return kpi_df


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute 3 KPI metrics from orders_clean.")
    parser.add_argument("--db", default="data/mvp.db", help="Path to SQLite database.")
    args = parser.parse_args()

    kpis = compute_kpis(Path(args.db))
    print("Computed KPI metrics:")
    print(kpis.to_string(index=False))


if __name__ == "__main__":
    main()
