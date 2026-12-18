import os
import numpy as np
import pandas as pd

def load_raw_retail_data(data_dir: str, seed: int = 42) -> pd.DataFrame:
    """Loads the official UCI Online Retail II Excel workbook (both sheets) from data_dir."""
    xlsx_path = os.path.join(data_dir, "online_retail_II.xlsx")
    if not os.path.exists(xlsx_path):
        raise FileNotFoundError(f"Could not find online_retail_II.xlsx in {data_dir}")

    print("   -> Reading official UCI Excel workbook (2009-2010 & 2010-2011 sheets)...")
    sheets = pd.read_excel(xlsx_path, sheet_name=None, engine="openpyxl")
    df = pd.concat(sheets.values(), ignore_index=True)

    df = df.rename(columns={
        "Invoice": "invoice_no", "InvoiceNo": "invoice_no",
        "StockCode": "stock_code", "Description": "description",
        "Quantity": "quantity", "InvoiceDate": "invoice_date",
        "Price": "unit_price", "UnitPrice": "unit_price",
        "Customer ID": "customer_id", "CustomerID": "customer_id",
        "Country": "country"
    })
    return df


def clean_and_reconcile_returns(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Separates cancelled invoices ('C'-prefixed) and cleans net valid transactions."""
    raw_count = len(raw_df)
    cancel_mask = raw_df["invoice_no"].astype(str).str.startswith("C") | (raw_df["quantity"] <= 0)
    cancelled_df = raw_df[cancel_mask].copy()
    cancelled_val = float((cancelled_df["quantity"].abs() * cancelled_df["unit_price"]).sum())

    valid_df = raw_df[(~cancel_mask) & (raw_df["customer_id"].notna()) & (raw_df["unit_price"] > 0)].copy()
    valid_df["customer_id"] = valid_df["customer_id"].astype(int)
    valid_df["invoice_date"] = pd.to_datetime(valid_df["invoice_date"]).dt.strftime("%Y-%m-%d %H:%M:%S")
    valid_df["line_total"] = (valid_df["quantity"] * valid_df["unit_price"]).round(2)

    valid_rev = float(valid_df["line_total"].sum())
    leakage_pct = round((cancelled_val / (valid_rev + cancelled_val)) * 100, 2)

    stats = {
        "raw_rows": raw_count,
        "valid_rows": len(valid_df),
        "cancelled_rows": len(cancelled_df),
        "cancel_leakage_pct": leakage_pct,
    }
    return valid_df, stats
