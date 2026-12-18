# Executive Report — Customer Inactivity Risk, Cohort Retention & Revenue Scenarios

## 1. Business Objective
Evaluate customer purchase behavior across **1,067,371 retail transactions (5,878 active customers)** from the **UCI Online Retail II** dataset in **PostgreSQL** to quantify order cancellation leakage, isolate RFM-based inactivity risk segments, and model win-back revenue scenarios.

## 2. Key Measured Findings

| RFM Customer Segment | Customers | Share (%) | Avg Recency (Days) | Avg Frequency | Net Revenue | Revenue Share (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Champions** | 1,307 | 22.24% | 19.3 | 16.99 | 12,160,835.41 | 68.54% |
| **Loyal Customers** | 1,395 | 23.73% | 70.8 | 5.45 | 2,887,161.30 | 16.27% |
| **High-Risk Inactive (Churn Risk)** | 865 | 14.72% | 374.7 | 4.46 | 1,889,237.59 | 10.65% |
| **Occasional / Low-Value** | 2,311 | 39.32% | 317.0 | 1.43 | 806,194.86 | 4.54% |
| **Total Active Customers** | **5,878** | **100.00%** | — | — | **17,743,429.16** | **100.00%** |

* **Order Cancellation Leakage:** **7.93%** of gross order value was lost to `C`-prefixed cancelled invoices, leaving **805,549 valid net transactions**.
* **Cohort Retention Curve:** Monthly acquisition cohorts retained **21.2%** of buyers in Month 1 and **21.6%** in Month 3, highlighting a steep first-to-second order drop-off.

## 3. Business Recommendations & Scenario Projections
1. **Automated 45-Day Second-Order Trigger:** Target first-time buyers between Day 30 and Day 45 to improve the **21.2% Month-1 retention rate**.
2. **High-Monetary Win-Back Campaign:** Prioritize the **865 High-Risk Inactive** accounts (`1.89M` historical spend); sensitivity modeling (`output/retention_scenario_model.xlsx`) shows that reactivating **10%–15%** of this tier corresponds to **188.9K–283.4K** in projected gross revenue recovery.
3. **Top-Returned SKU Audit:** Review product listings and fulfillment on high-cancellation invoices to reduce the **7.93%** gross order leakage.

