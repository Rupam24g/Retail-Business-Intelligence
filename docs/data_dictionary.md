# Data dictionary

| Field | Meaning | Notes |
|---|---|---|
| InvoiceNo | Invoice identifier | Values beginning with C are commonly cancellation indicators in this dataset |
| StockCode | Product code | Treat as text to preserve formatting |
| Description | Product description | May be missing or inconsistent |
| Quantity | Units on invoice line | Negative values can indicate returns/corrections |
| InvoiceDate | Transaction timestamp | Parse as datetime |
| UnitPrice | Unit price supplied in source | Confirm currency/source interpretation |
| CustomerID | Customer identifier | Missing for some rows |
| Country | Customer country field | Source label, not necessarily shipping destination |
| line_value | Quantity × UnitPrice | Transaction line value, not profit |

Derived fields:
- `is_cancelled_invoice`: invoice identifier begins with C.
- `is_return_or_negative_qty`: quantity is negative.
- `is_return_or_cancel`: either condition is true.
- `sales_line_value_proxy`: line value for rows not flagged as cancellation/return; not audited net revenue.
