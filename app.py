import sqlite3
from pathlib import Path

import pandas as pd
import streamlit as st


DB_PATH = Path("data/mvp.db")


def read_table(query: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


st.set_page_config(page_title="Data Engineering MVP", page_icon=":bar_chart:", layout="wide")
st.title("CSV -> Raw -> Transform -> 3 Metrics")

if not DB_PATH.exists():
    st.error("Database not found. Run: python src/run_pipeline.py")
    st.stop()

try:
    kpis = read_table("SELECT metric_name, metric_value FROM kpi_metrics")
    clean_orders = read_table("SELECT order_date, amount, category FROM orders_clean")
except Exception:
    st.error("Required tables are missing. Run: python src/run_pipeline.py")
    st.stop()

kpi_map = {row["metric_name"]: row["metric_value"] for _, row in kpis.iterrows()}

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${kpi_map.get('total_revenue', 0):,.2f}")
col2.metric("Total Orders", f"{int(kpi_map.get('total_orders', 0)):,}")
col3.metric("Avg Order Value", f"${kpi_map.get('avg_order_value', 0):,.2f}")

st.subheader("Daily Revenue")
daily_revenue = (
    clean_orders.groupby("order_date", as_index=False)["amount"].sum().sort_values("order_date")
)
st.line_chart(daily_revenue.set_index("order_date")["amount"])

st.subheader("Transformed Data Preview")
st.dataframe(clean_orders, use_container_width=True)
