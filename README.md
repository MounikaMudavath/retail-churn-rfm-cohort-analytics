# Customer Churn & Retention Analytics (UCI Online Retail II)

End-to-end **PostgreSQL, Python, Excel, and Power BI** customer analytics pipeline evaluating **1,067,371 retail transactions (5,878 active customers)** from the [UCI Online Retail II Dataset](https://uci.edu).

## Key Highlights
* **Data Cleaning & Return Audit (`src/extract_and_clean.py`):** Separated cancelled invoices (`7.93%` gross order leakage) across both 2009–2011 sheets to isolate **805,549 valid net transactions**.
* **PostgreSQL RFM & Cohort Modeling (`sql/`):** Built indexed views (`NTILE(5)` RFM scoring & `DATE_TRUNC` acquisition cohorts), identifying **865 High-Risk Inactive buyers (14.72%)** holding **10.65% of net revenue** and **21.2% Month-1 cohort retention**.
* **Scenario Sensitivity & Business Findings (`EXECUTIVE_REPORT.md`):** Exported segment summaries and an Excel What-If reactivation model (`output/retention_scenario_model.xlsx`).

## How to Run
```bash
pip install -r requirements.txt
set PG_PASSWORD=your_postgres_password
python src/run_pipeline.py
```

