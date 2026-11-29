# Retail Business Intelligence

End-to-end portfolio analysis using the UCI Online Retail dataset.

## Source
[UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) · DOI [10.24432/C5BW33](https://doi.org/10.24432/C5BW33) · CC BY 4.0. The dataset contains 541,909 transaction lines from December 2010 to December 2011.

## Run locally
pip install -r requirements.txt
python src/analyze_retail.py --input "data/raw/Online Retail.xlsx" --output-dir outputs
python src/create_charts.py --input-dir outputs

## Full analysis on GitHub
Open Actions and run **Retail BI Full Dataset Analysis**. The workflow downloads the original UCI workbook at run time, executes the pipeline, validates the full row count, creates PNG charts and publishes the artifact `retail-full-dataset-analysis` for 90 days. The raw workbook is not committed to Git.

## Outputs
Cleaned transaction lines; monthly, country and product KPI tables; customer RFM; data-quality report; summary; monthly trend, top-country and top-product charts.

## Metric caveats
Sales value proxy includes positive-quantity, positive-unit-price lines and excludes cancellation invoices and negative quantities. It is not profit or audited net revenue. RFM is descriptive and uses identified customers only. See docs/dashboard_spec.md.
