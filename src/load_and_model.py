import os
import pandas as pd
from urllib.parse import quote_plus
from sqlalchemy import create_engine, text

def get_postgres_engine():
    user = os.getenv("PG_USER", "postgres")
    password = quote_plus(os.getenv("PG_PASSWORD", "YOUR_PASSWORD"))
    host = os.getenv("PG_HOST", "localhost")
    port = os.getenv("PG_PORT", "5432")
    db = os.getenv("PG_DB", "analytics_portfolio")
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

def load_retail_to_postgres(engine, clean_df: pd.DataFrame, sql_dir: str):
    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS retail;"))
        conn.execute(text("DROP VIEW IF EXISTS retail.vw_rfm_segments CASCADE;"))
        conn.execute(text("DROP VIEW IF EXISTS retail.vw_cohort_retention CASCADE;"))

    clean_df.to_sql("transactions_clean", engine, schema="retail", if_exists="replace", index=False)

    with open(os.path.join(sql_dir, "01_schema_and_indexes.sql"), "r", encoding="utf-8") as f:
        ddl_sql = f.read()
    with open(os.path.join(sql_dir, "02_rfm_and_cohort_views.sql"), "r", encoding="utf-8") as f:
        views_sql = f.read()

    with engine.begin() as conn:
        conn.execute(text(ddl_sql))
        conn.execute(text(views_sql))

def build_scenario_projection_excel(seg_summary: pd.DataFrame, out_path: str):
    """Creates an Excel What-If Scenario Sensitivity model for win-back campaigns."""
    inactive_row = seg_summary[seg_summary["customer_segment"] == "High-Risk Inactive (Churn Risk)"]
    at_risk_rev = float(inactive_row["total_revenue"].iloc[0]) if not inactive_row.empty else 0.0
    at_risk_cust = int(inactive_row["customers"].iloc[0]) if not inactive_row.empty else 0

    scenarios = []
    for rate in [0.05, 0.10, 0.15, 0.20]:
        scenarios.append({
            "Scenario_Label": f"Reactivate {int(rate*100)}% of High-Risk Inactive Segment",
            "Target_Customers_Reactivated": int(round(at_risk_cust * rate)),
            "Projected_Gross_Revenue_Recovered": round(at_risk_rev * rate, 2),
            "Model_Caveat": "Scenario projection based on historical segment spend; not realized profit"
        })
    scen_df = pd.DataFrame(scenarios)

    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        seg_summary.to_excel(writer, sheet_name="RFM_Segment_Summary", index=False)
        scen_df.to_excel(writer, sheet_name="WinBack_Scenario_Model", index=False)
