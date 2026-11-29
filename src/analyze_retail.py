"""Reproducible analysis for the UCI Online Retail workbook.

Usage:
  python src/analyze_retail.py --input "data/raw/Online Retail.xlsx" --output-dir outputs
No business results are assumed; all metrics are calculated from the supplied file.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED = {"InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate", "UnitPrice", "Country"}

def load_data(path: Path) -> pd.DataFrame:
    if path.suffix.lower() in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
    elif path.suffix.lower() == ".csv":
        df = pd.read_csv(path, encoding="utf-8-sig")
    else:
        raise ValueError("Input must be .xlsx, .xls, or .csv")
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df

def prepare(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    raw_rows = len(df)
    out = df.copy()
    out["InvoiceDate"] = pd.to_datetime(out["InvoiceDate"], errors="coerce")
    for col in ["Quantity", "UnitPrice"]:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    out["CustomerID"] = out["CustomerID"].astype("string") if "CustomerID" in out else pd.Series(pd.NA, index=out.index, dtype="string")
    out["Description"] = out["Description"].astype("string").str.strip()
    out["Country"] = out["Country"].astype("string").str.strip()
    out["InvoiceNo"] = out["InvoiceNo"].astype("string").str.strip()
    out["is_cancelled_invoice"] = out["InvoiceNo"].str.upper().str.startswith("C", na=False)
    out["is_return_or_negative_qty"] = out["Quantity"].lt(0)
    out["is_return_or_cancel"] = out["is_cancelled_invoice"] | out["is_return_or_negative_qty"]
    out["line_value"] = out["Quantity"] * out["UnitPrice"]
    invalid_date = int(out["InvoiceDate"].isna().sum())
    invalid_numeric = int(out[["Quantity", "UnitPrice"]].isna().any(axis=1).sum())
    duplicate_rows = int(out.duplicated().sum())
    report = {
        "source_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "missing_customer_id_rows": int(out["CustomerID"].isna().sum()),
        "missing_description_rows": int(out["Description"].isna().sum()),
        "invalid_invoice_date_rows": invalid_date,
        "invalid_numeric_rows": invalid_numeric,
        "cancellation_or_negative_quantity_rows": int(out["is_return_or_cancel"].sum()),
    }
    out = out.drop_duplicates()
    out = out.dropna(subset=["InvoiceDate", "Quantity", "UnitPrice", "InvoiceNo", "StockCode"])
    return out, report

def analyze(df: pd.DataFrame, output: Path) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    d = df.copy()
    d["month"] = d["InvoiceDate"].dt.to_period("M").astype(str)
    d["gross_line_value"] = d["line_value"]
    d["sales_line_value_proxy"] = np.where(d["is_return_or_cancel"], 0, d["line_value"])
    d["is_sale_line"] = ~d["is_return_or_cancel"]
    monthly = d.groupby("month", as_index=False).agg(
        invoice_lines=("InvoiceNo", "size"),
        invoices=("InvoiceNo", "nunique"),
        units=("Quantity", "sum"),
        gross_line_value=("gross_line_value", "sum"),
        sales_value_proxy=("sales_line_value_proxy", "sum"),
        countries=("Country", "nunique"),
    )
    country = d.groupby("Country", dropna=False, as_index=False).agg(
        invoices=("InvoiceNo", "nunique"),
        sales_value_proxy=("sales_line_value_proxy", "sum"),
        units=("Quantity", "sum"),
    ).sort_values("sales_value_proxy", ascending=False)
    product = d[d["is_sale_line"]].groupby(["StockCode", "Description"], dropna=False, as_index=False).agg(
        units=("Quantity", "sum"), sales_value_proxy=("sales_line_value_proxy", "sum"),
        invoices=("InvoiceNo", "nunique")
    ).sort_values("sales_value_proxy", ascending=False)
    identified = d[d["CustomerID"].notna() & d["is_sale_line"]].copy()
    if not identified.empty:
        ref_date = identified["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)
        rfm = identified.groupby("CustomerID").agg(
            recency_days=("InvoiceDate", lambda s: int((ref_date - s.max().normalize()).days)),
            frequency_invoices=("InvoiceNo", "nunique"),
            monetary_value=("sales_line_value_proxy", "sum"),
        ).reset_index()
        # Rank-based quintiles avoid hard-coded business thresholds; duplicate bins are handled.
        for col, label in [("recency_days", "R"), ("frequency_invoices", "F"), ("monetary_value", "M")]:
            ascending = col == "recency_days"
            rfm[label] = rfm[col].rank(method="first", ascending=ascending, pct=True).mul(5).apply(np.ceil).clip(1,5).astype(int)
        rfm["rfm_score"] = rfm[["R","F","M"]].astype(str).agg("".join, axis=1)
    else:
        rfm = pd.DataFrame(columns=["CustomerID","recency_days","frequency_invoices","monetary_value","R","F","M","rfm_score"])
    d.to_csv(output / "cleaned_transactions.csv", index=False)
    monthly.to_csv(output / "monthly_kpis.csv", index=False)
    country.to_csv(output / "country_kpis.csv", index=False)
    product.to_csv(output / "product_kpis.csv", index=False)
    rfm.to_csv(output / "customer_rfm.csv", index=False)
    summary = {
        "rows_after_cleaning": int(len(d)),
        "unique_invoices": int(d["InvoiceNo"].nunique()),
        "unique_products": int(d["StockCode"].nunique()),
        "unique_countries": int(d["Country"].nunique()),
        "identified_customers": int(d["CustomerID"].nunique()),
        "sales_value_proxy": float(d.loc[d["is_sale_line"], "line_value"].sum()),
        "currency_note": "Source prices are presented as supplied; confirm source currency before interpreting.",
    }
    pd.Series(summary, name="value").to_csv(output / "summary.csv", header=True)
    return summary

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output-dir", default=Path("outputs"), type=Path)
    args = p.parse_args()
    raw = load_data(args.input)
    cleaned, quality = prepare(raw)
    summary = analyze(cleaned, args.output_dir)
    pd.Series(quality, name="count").to_csv(args.output_dir / "data_quality.csv", header=True)
    print("Data quality:", quality)
    print("Summary:", summary)
    print(f"Outputs written to: {args.output_dir.resolve()}")

if __name__ == "__main__":
    main()
