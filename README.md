# Retail Business Intelligence

An end-to-end analytics portfolio project using the **UCI Online Retail** transaction dataset. Demonstrates data quality assessment, exploratory analysis, SQL KPI reporting and a Power BI-ready output layer.

## Business questions
- How do sales and order volumes change by month?
- Which countries, products and customers contribute most to invoice value?
- What share of rows are cancellations/returns or lack a customer identifier?
- How concentrated is revenue among top customers?
- How can recency, frequency and monetary value support descriptive segmentation?

## Dataset
- Source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- DOI: [10.24432/C5BW33](https://doi.org/10.24432/C5BW33)
- Historical period: December 2010–December 2011.
- Place downloaded workbook at `data/raw/Online Retail.xlsx`.

Invoice line value is **not profit**. Costs, marketing spend and margin are not supplied. Cancellation/return flags are derived from invoice and quantity conventions. Missing customer IDs cannot be attributed to individual customers.

## Run
```bash
pip install -r requirements.txt
python src/analyze_retail.py --input "data/raw/Online Retail.xlsx" --output-dir outputs
```

The pipeline creates cleaned transactions, monthly/country/product aggregates, customer RFM and data-quality outputs from the file you supply. No results are hard-coded.

## Project structure
- `src/analyze_retail.py` — reproducible cleaning and analysis.
- `sql/retail_kpi_queries.sql` — SQL KPI examples.
- `docs/data_dictionary.md` — field definitions and caveats.
- `docs/dashboard_spec.md` — Power BI dashboard specification.

## Limitations
Public historical dataset, not a live retailer deployment. No product costs, campaign exposures, stock levels or customer-contact records; causal retention uplift, profit and campaign ROI cannot be inferred.
