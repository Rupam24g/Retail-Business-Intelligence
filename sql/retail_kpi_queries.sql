-- Load cleaned_transactions.csv into a table named retail_transactions.
-- SQL is ANSI-style; date functions may need small dialect-specific changes.
-- Revenue fields are proxies based on line value, not profit.

-- Monthly trend
SELECT DATE_TRUNC('month', InvoiceDate) AS sales_month,
       COUNT(DISTINCT InvoiceNo) AS invoices,
       SUM(CASE WHEN is_return_or_cancel = FALSE THEN line_value ELSE 0 END) AS sales_value_proxy
FROM retail_transactions
GROUP BY 1 ORDER BY 1;

-- Country contribution
SELECT Country,
       COUNT(DISTINCT InvoiceNo) AS invoices,
       SUM(CASE WHEN is_return_or_cancel = FALSE THEN line_value ELSE 0 END) AS sales_value_proxy
FROM retail_transactions
GROUP BY Country ORDER BY sales_value_proxy DESC;

-- Product ranking
SELECT StockCode, Description,
       SUM(Quantity) AS units,
       SUM(CASE WHEN is_return_or_cancel = FALSE THEN line_value ELSE 0 END) AS sales_value_proxy
FROM retail_transactions
GROUP BY StockCode, Description
ORDER BY sales_value_proxy DESC;

-- Customer-level descriptive value (identified customers only)
SELECT CustomerID,
       COUNT(DISTINCT CASE WHEN is_return_or_cancel = FALSE THEN InvoiceNo END) AS purchase_invoices,
       SUM(CASE WHEN is_return_or_cancel = FALSE THEN line_value ELSE 0 END) AS sales_value_proxy,
       MAX(InvoiceDate) AS last_observed_purchase
FROM retail_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY sales_value_proxy DESC;

-- Cancellation/return monitoring
SELECT Country,
       COUNT(*) AS transaction_lines,
       SUM(CASE WHEN is_return_or_cancel THEN 1 ELSE 0 END) AS flagged_lines,
       1.0 * SUM(CASE WHEN is_return_or_cancel THEN 1 ELSE 0 END) / NULLIF(COUNT(*),0) AS flagged_line_share
FROM retail_transactions
GROUP BY Country ORDER BY flagged_line_share DESC;
