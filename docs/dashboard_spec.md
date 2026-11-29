# Power BI dashboard specification — UCI Online Retail

## Dataset and grain
UCI Online Retail contains 541,909 transaction lines from December 2010 to December 2011. Each row is an invoice line. Preserve InvoiceNo, StockCode and CustomerID as identifiers, not numeric measures.

## Page 1 — Executive overview
KPI cards: sales value proxy (GBP), distinct invoices, identified customers, positive sale units and flagged cancellation/return lines. Monthly trend: sales value proxy and invoice count. Slicers: date and country.

## Page 2 — Geography
Top 10 countries by sales value proxy; country table with invoice count, units and sales value proxy.

## Page 3 — Product performance
Top products by sales value proxy and units; product detail table by StockCode and Description.

## Page 4 — Customer segmentation
RFM distribution and customer detail. Recency is measured against one day after the latest observed invoice date. Frequency is distinct invoices. Monetary value is the positive-sale line-value proxy. Quintiles are relative ranks within this dataset.

## Page 5 — Data quality
Missing CustomerID and Description; duplicate rows; invalid dates/numerics; cancellation invoices; negative quantities; nonpositive unit prices. Keep overlapping flags distinct.

## Model
Load cleaned_transactions.csv as the fact table. Create a calendar dimension related to InvoiceDate. Add Country, Product and Customer dimensions only after validating key uniqueness.

## DAX starter measures
Invoice Count = DISTINCTCOUNT(cleaned_transactions[InvoiceNo])

Sales Value Proxy GBP = SUM(cleaned_transactions[sales_value_proxy])

Identified Customers = CALCULATE(DISTINCTCOUNT(cleaned_transactions[CustomerID]), NOT ISBLANK(cleaned_transactions[CustomerID]))

Flagged Lines = CALCULATE(COUNTROWS(cleaned_transactions), cleaned_transactions[is_return_or_cancel] = TRUE())

## Interpretation guardrails
Sales value proxy is not profit, margin or audited net revenue. The dataset contains no cost, marketing, inventory or campaign exposure data. RFM excludes transactions without CustomerID and is descriptive, not predictive.
