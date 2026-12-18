import os
import pandas as pd
from extract_and_clean import load_raw_retail_data, clean_and_reconcile_returns
from load_and_model import get_postgres_engine, load_retail_to_postgres, build_scenario_projection_excel

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    sql_dir = os.path.join(base_dir, "sql")
    out_dir = os.path.join(base_dir, "output")
    os.makedirs(out_dir, exist_ok=True)

    print("1. Extracting & Cleaning Retail Transaction Data...")
    raw_df = load_raw_retail_data(data_dir)
    clean_df, stats = clean_and_reconcile_returns(raw_df)
    print(f"   -> Raw Rows: {stats['raw_rows']:,} | Valid Net Rows: {stats['valid_rows']:,} | Cancellation Leakage: {stats['cancel_leakage_pct']}%")

    print("2. Loading PostgreSQL [retail] Schema & Creating RFM/Cohort Views...")
    engine = get_postgres_engine()
    load_retail_to_postgres(engine, clean_df, sql_dir)

    rfm_df = pd.read_sql("SELECT * FROM retail.vw_rfm_segments;", engine)
    cohort_df = pd.read_sql("SELECT * FROM retail.vw_cohort_retention;", engine)

    seg_summary = (
        rfm_df.groupby("customer_segment", as_index=False)
        .agg(customers=("customer_id", "count"), avg_recency_days=("recency_days", "mean"), avg_frequency=("frequency", "mean"), total_revenue=("monetary", "sum"))
        .sort_values("total_revenue", ascending=False)
    )
    seg_summary["customer_share_pct"] = (seg_summary["customers"] / len(rfm_df) * 100).round(2)
    seg_summary["revenue_share_pct"] = (seg_summary["total_revenue"] / seg_summary["total_revenue"].sum() * 100).round(2)
    seg_summary["avg_recency_days"] = seg_summary["avg_recency_days"].round(1)
    seg_summary["avg_frequency"] = seg_summary["avg_frequency"].round(2)

    cohort_pivot = cohort_df.pivot(index="cohort_month", columns="month_index", values="retention_pct")

    rfm_df.to_csv(os.path.join(out_dir, "rfm_customer_segments.csv"), index=False)
    seg_summary.to_csv(os.path.join(out_dir, "rfm_segment_summary.csv"), index=False)
    cohort_pivot.to_csv(os.path.join(out_dir, "cohort_retention_matrix.csv"))
    build_scenario_projection_excel(seg_summary, os.path.join(out_dir, "retention_scenario_model.xlsx"))

    print(f"\n3. PostgreSQL RFM & Cohort Analysis Complete ({len(rfm_df):,} Active Customers):")
    print(seg_summary.to_string(index=False))
    print(f"\n   -> Avg Month-1 Retention: {round(cohort_pivot[1].dropna().mean(), 1)}% | Month-3 Retention: {round(cohort_pivot[3].dropna().mean(), 1)}%")
    print("   -> Exported CSVs & Excel Scenario Workbook (output/retention_scenario_model.xlsx).")
