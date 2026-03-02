import argparse
import sqlite3
from pathlib import Path

import pandas as pd


def load_csv_to_raw_table(csv_path: Path, db_path: Path, table_name: str = "raw_orders") -> int:
    csv_path = csv_path.resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)

    with sqlite3.connect(db_path) as conn:
        conn.execute(f"DROP TABLE IF EXISTS {table_name}")
        df.to_sql(table_name, conn, if_exists="replace", index=False)

    return len(df)


def main() -> None:
    parser = argparse.ArgumentParser(description="Load CSV into a SQLite raw table.")
    parser.add_argument("--csv", default="data/orders.csv", help="Path to source CSV.")
    parser.add_argument("--db", default="data/mvp.db", help="Path to SQLite database.")
    args = parser.parse_args()

    rows = load_csv_to_raw_table(Path(args.csv), Path(args.db))
    print(f"Loaded {rows} rows into raw_orders table.")


if __name__ == "__main__":
    main()
