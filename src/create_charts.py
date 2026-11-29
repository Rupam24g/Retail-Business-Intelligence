"""Create presentation charts from pipeline CSV outputs."""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input-dir",type=Path,default=Path("outputs"))
    a=p.parse_args()
    out=a.input_dir/"figures"
    out.mkdir(parents=True,exist_ok=True)
    monthly=pd.read_csv(a.input_dir/"monthly_kpis.csv")
    country=pd.read_csv(a.input_dir/"country_kpis.csv")
    product=pd.read_csv(a.input_dir/"product_kpis.csv")
    rfm=pd.read_csv(a.input_dir/"customer_rfm.csv")
    def save(fig,name):
        fig.tight_layout()
        fig.savefig(out/name,dpi=160,bbox_inches="tight")
        plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,5))
    ax.plot(monthly["month"],monthly["sales_value_proxy"],marker="o")
    ax.set(title="Monthly sales value proxy",xlabel="Month",ylabel="Value (GBP)")
    ax.tick_params(axis="x",rotation=45)
    save(fig,"monthly_sales_value_proxy.png")
    fig,ax=plt.subplots(figsize=(10,6))
    top=country.head(10).sort_values("sales_value_proxy")
    ax.barh(top["Country"].astype(str),top["sales_value_proxy"])
    ax.set(title="Top 10 countries by sales value proxy",xlabel="Value (GBP)",ylabel="Country")
    save(fig,"top_countries.png")
    fig,ax=plt.subplots(figsize=(10,6))
    top=product.head(10).sort_values("sales_value_proxy")
    ax.barh(top["Description"].fillna("Unknown").astype(str),top["sales_value_proxy"])
    ax.set(title="Top 10 products by sales value proxy",xlabel="Value (GBP)",ylabel="Product")
    save(fig,"top_products.png")
    if not rfm.empty:
        fig,ax=plt.subplots(figsize=(8,5))
        rfm["rfm_score"].value_counts().head(15).sort_values().plot(kind="barh",ax=ax)
        ax.set(title="Most frequent RFM score combinations",xlabel="Customers",ylabel="RFM score")
        save(fig,"rfm_score_distribution.png")
    print(f"Charts saved to {out}")
if __name__=="__main__": main()
