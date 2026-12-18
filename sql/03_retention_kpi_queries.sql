-- 1. Executive RFM Segment Revenue & Risk Summary
SELECT
    customer_segment,
    COUNT(*) AS customer_count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS customer_share_pct,
    ROUND(AVG(recency_days)::numeric, 1) AS avg_recency_days,
    ROUND(AVG(frequency)::numeric, 2) AS avg_frequency,
    ROUND(SUM(monetary)::numeric, 2) AS total_revenue,
    ROUND(100.0 * SUM(monetary) / SUM(SUM(monetary)) OVER (), 2) AS revenue_share_pct
FROM retail.vw_rfm_segments
GROUP BY customer_segment
ORDER BY total_revenue DESC;

-- 2. Average Retention Curve Across All Cohorts (Month 0 to Month 6)
SELECT
    month_index,
    COUNT(DISTINCT cohort_month) AS cohorts_observed,
    ROUND(AVG(retention_pct)::numeric, 2) AS avg_retention_pct
FROM retail.vw_cohort_retention
WHERE month_index BETWEEN 0 AND 6
GROUP BY month_index
ORDER BY month_index;

-- 3. Top 15 High-Value Inactive Customers for Win-Back Outreach
SELECT
    customer_id,
    country,
    recency_days,
    frequency,
    monetary
FROM retail.vw_rfm_segments
WHERE customer_segment = 'High-Risk Inactive (Churn Risk)'
ORDER BY monetary DESC
LIMIT 15;
