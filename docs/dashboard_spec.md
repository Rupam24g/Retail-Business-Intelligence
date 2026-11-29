# Power BI dashboard specification

## Page 1 — Executive overview
Cards: sales value proxy, unique invoices, units, unique customers, flagged return/cancellation line share. Trend: monthly invoices and sales value proxy. Slicers: date, country.

## Page 2 — Product and geography
Top products by sales value proxy and units; country contribution; drill-through to product and country detail.

## Page 3 — Customer analysis
RFM distribution, customer recency, frequency and monetary value. State clearly that RFM is descriptive and based only on customers with an ID.

## Page 4 — Data quality
Missing CustomerID, missing descriptions, duplicate rows, invalid dates/numerics, negative quantities and cancellation invoice counts.

## Model
Use a cleaned transaction fact table. Create Date, Country, Product and Customer dimensions only when relationships are validated. Keep cancellation/return flags visible.

## Measures (DAX starting points)
```DAX
Invoice Count = DISTINCTCOUNT(retail_transactions[InvoiceNo])
Sales Value Proxy =
CALCULATE(SUM(retail_transactions[line_value]),
    retail_transactions[is_return_or_cancel] = FALSE())
Flagged Lines =
CALCULATE(COUNTROWS(retail_transactions),
    retail_transactions[is_return_or_cancel] = TRUE())
Flagged Line Share = DIVIDE([Flagged Lines], COUNTROWS(retail_transactions))
```

Do not label the sales value proxy as profit or margin. Validate data types, date relationships and boolean syntax in the target Power BI model before publishing.
