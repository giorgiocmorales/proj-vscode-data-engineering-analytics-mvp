from pathlib import Path

from load_raw import load_csv_to_raw_table
from metrics import compute_kpis
from transform import transform_raw_to_clean


def main() -> None:
    csv_path = Path("data/orders.csv")
    db_path = Path("data/mvp.db")

    raw_rows = load_csv_to_raw_table(csv_path, db_path)
    clean_rows = transform_raw_to_clean(db_path)
    kpis = compute_kpis(db_path)

    print(f"Raw rows loaded: {raw_rows}")
    print(f"Clean rows transformed: {clean_rows}")
    print("KPI metrics ready:")
    print(kpis.to_string(index=False))


if __name__ == "__main__":
    main()
