CREATE SCHEMA IF NOT EXISTS retail;

CREATE INDEX IF NOT EXISTS idx_retail_cust_id
    ON retail.transactions_clean (customer_id);

CREATE INDEX IF NOT EXISTS idx_retail_inv_date
    ON retail.transactions_clean (invoice_date);

CREATE INDEX IF NOT EXISTS idx_retail_country
    ON retail.transactions_clean (country);
