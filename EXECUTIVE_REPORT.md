# Executive Report — Customer Inactivity Risk, Cohort Retention & Revenue Scenarios

## 1. Business Objective
Evaluate customer purchase behavior across **86,714 retail transactions (4,348 active customers)** in **PostgreSQL** to quantify order cancellation leakage, isolate RFM-based inactivity risk segments, and model win-back revenue scenarios.

## 2. Measured Findings
* **Order Cancellation Leakage:** **3.28%** of gross order value was lost to `C`-prefixed cancelled invoices, leaving **82,591 valid net transactions**.
* **RFM Inactivity Risk:** **620 customers (14.26%)** fell into the **High-Risk Inactive** tier (high historical monetary value, average `263.7` days since last order), holding **12.81% of total net revenue**.
* **Cohort Retention Decay:** Monthly acquisition cohorts retained **47.9%** of buyers in Month 1 and **29.6%** in Month 3, showing the steepest drop-off between first and second purchase.

## 3. Business Recommendations & Scenario Projections
1. **Automated 45-Day Second-Order Trigger:** Target new buyers between Day 30 and Day 45 to lift Month-1 cohort retention above 50%.
2. **High-Monetary Win-Back Campaign:** Prioritize the **620 High-Risk Inactive** accounts; scenario modeling (`output/retention_scenario_model.xlsx`) indicates reactivating **10%–15%** of this segment represents **$44.9K–$67.4K** in projected gross revenue recovery.
3. **Top-Returned SKU Audit:** Review product listings on high-cancellation invoices to reduce the **3.28%** gross order leakage.
