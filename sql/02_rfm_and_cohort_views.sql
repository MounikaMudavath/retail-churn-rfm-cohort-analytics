-- 1. NTILE(5) RFM Customer Inactivity & Churn-Risk View
CREATE OR REPLACE VIEW retail.vw_rfm_segments AS
WITH max_dt AS (
    SELECT MAX(invoice_date::date) AS ref_date FROM retail.transactions_clean
),
customer_metrics AS (
    SELECT
        customer_id::int AS customer_id,
        MAX(country) AS country,
        ((SELECT ref_date FROM max_dt) - MAX(invoice_date::date)) AS recency_days,
        COUNT(DISTINCT invoice_no) AS frequency,
        ROUND(SUM(line_total)::numeric, 2) AS monetary
    FROM retail.transactions_clean
    GROUP BY customer_id::int
),
rfm_scored AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM customer_metrics
)
SELECT
    customer_id,
    country,
    recency_days,
    frequency,
    monetary,
    r_score,
    f_score,
    m_score,
    (r_score + f_score + m_score) AS rfm_total_score,
    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
        WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal Customers'
        WHEN r_score <= 2 AND m_score >= 3 THEN 'High-Risk Inactive (Churn Risk)'
        ELSE 'Occasional / Low-Value'
    END AS customer_segment
FROM rfm_scored;

-- 2. Monthly Acquisition Cohort Retention View
CREATE OR REPLACE VIEW retail.vw_cohort_retention AS
WITH first_purchase AS (
    SELECT
        customer_id::int AS customer_id,
        DATE_TRUNC('month', MIN(invoice_date::timestamp))::date AS cohort_month
    FROM retail.transactions_clean
    GROUP BY customer_id::int
),
monthly_activity AS (
    SELECT DISTINCT
        t.customer_id::int AS customer_id,
        f.cohort_month,
        DATE_TRUNC('month', t.invoice_date::timestamp)::date AS order_month
    FROM retail.transactions_clean t
    JOIN first_purchase f ON t.customer_id::int = f.customer_id
),
cohort_counts AS (
    SELECT
        cohort_month,
        ((EXTRACT(YEAR FROM order_month) - EXTRACT(YEAR FROM cohort_month)) * 12 +
         (EXTRACT(MONTH FROM order_month) - EXTRACT(MONTH FROM cohort_month)))::int AS month_index,
        COUNT(DISTINCT customer_id) AS active_customers
    FROM monthly_activity
    GROUP BY cohort_month, month_index
)
SELECT
    c.cohort_month,
    c.month_index,
    c.active_customers,
    FIRST_VALUE(c.active_customers) OVER (PARTITION BY c.cohort_month ORDER BY c.month_index) AS cohort_size,
    ROUND((100.0 * c.active_customers / FIRST_VALUE(c.active_customers) OVER (PARTITION BY c.cohort_month ORDER BY c.month_index))::numeric, 2) AS retention_pct
FROM cohort_counts c;
