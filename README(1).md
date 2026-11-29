# Retail Business Intelligence & Sales Analytics

**Portfolio project | Python · SQL (SQLite) · Power BI · Excel**

An independent analysis of the public UCI Online Retail dataset (historical 2010–2011). This project demonstrates transaction cleaning, customer analytics, SQL reporting and dashboard design.

## Business questions
- How do monthly revenue, order volume and average order value change?
- Which products and countries contribute most to sales?
- How concentrated is customer revenue?
- Which customer segments may warrant retention or re-engagement analysis?

## Tools
Python, Pandas, NumPy, SQLite, SQL, Power BI Desktop, Power Query and DAX.

## Dataset
Source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online-retail)  
DOI: [10.24432/C5BW33](https://doi.org/10.24432/C5BW33)

The dataset contains historical retail transactions. It is not live company data and this is not work performed for the retailer.

## Planned repository structure
```text
Retail-Business-Intelligence/
├── README.md
├── data/
│   ├── raw/                 # Place downloaded source workbook here
│   └── processed/           # Generated outputs; do not commit sensitive data
├── src/
│   └── run_analysis.py
├── sql/
│   └── views.sql
├── powerbi/
│   ├── measures.dax
│   └── dashboard_blueprint.md
└── docs/
    └── data_dictionary.md
```

## Run the analysis
1. Download the UCI workbook and save it as `data/raw/online_retail.xlsx`.
2. Install dependencies: `pip install -r requirements.txt`.
3. Run: `python src/run_analysis.py`.
4. Execute `sql/views.sql` against the generated SQLite database.
5. Import the processed outputs into Power BI Desktop and use the DAX measures.

## Dashboard pages
1. **Executive Overview:** revenue, orders, customers, average order value and monthly trend.
2. **Product Performance:** top products by revenue and units.
3. **Customer Analytics:** RFM segments, recency, frequency and monetary value.
4. **Data Quality:** cancellations/returns, missing customer IDs, duplicates and date coverage.

## Business interpretation
Revenue is sales value, not profit. The source does not include product costs, marketing spend, inventory or campaign outcomes. Therefore profit, ROI and causal retention uplift cannot be calculated from this dataset alone. Any retention suggestion should be framed as a hypothesis for further testing.

## Publication status
This README is the project starting point. Add the reproducible analysis code, SQL views, DAX measures, screenshots and a `.pbix` only after each has been built and validated. Do not claim a public dashboard link until one is actually published.
