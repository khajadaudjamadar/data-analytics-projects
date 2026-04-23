from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "ecommerce_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])
    df["gross_sales"] = df["quantity"] * df["unit_price"]
    df["discount_amount"] = df["gross_sales"] * df["discount_pct"]
    df["net_sales"] = df["gross_sales"] - df["discount_amount"]
    df["total_cost"] = df["quantity"] * df["cost_price"]
    df["profit"] = df["net_sales"] - df["total_cost"]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


def print_kpis(df: pd.DataFrame) -> None:
    total_orders = df["order_id"].nunique()
    total_sales = df["net_sales"].sum()
    total_profit = df["profit"].sum()
    avg_order_value = total_sales / total_orders
    profit_margin = (total_profit / total_sales) * 100

    print("E-COMMERCE SALES DASHBOARD")
    print("-" * 40)
    print(f"Total Orders       : {total_orders}")
    print(f"Total Net Sales    : {total_sales:.2f}")
    print(f"Total Profit       : {total_profit:.2f}")
    print(f"Average Order Value: {avg_order_value:.2f}")
    print(f"Profit Margin      : {profit_margin:.2f}%")
    print()
    print("Top 5 Products by Revenue")
    print(df.groupby("product")["net_sales"].sum().sort_values(ascending=False).head(5))


def save_monthly_revenue_chart(df: pd.DataFrame) -> None:
    monthly = df.groupby("month", as_index=False)["net_sales"].sum()
    plt.figure(figsize=(9, 5))
    sns.barplot(data=monthly, x="month", y="net_sales", hue="month", palette="Blues_d", legend=False)
    plt.title("Monthly Net Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_revenue.png", dpi=200)
    plt.close()


def save_category_revenue_chart(df: pd.DataFrame) -> None:
    category_sales = df.groupby("category", as_index=False)["net_sales"].sum()
    plt.figure(figsize=(8, 5))
    sns.barplot(data=category_sales, x="category", y="net_sales", hue="category", palette="Set2", legend=False)
    plt.title("Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "category_revenue.png", dpi=200)
    plt.close()


def save_region_profit_chart(df: pd.DataFrame) -> None:
    region_profit = df.groupby("region", as_index=False)["profit"].sum()
    plt.figure(figsize=(8, 5))
    sns.barplot(data=region_profit, x="region", y="profit", hue="region", palette="Oranges", legend=False)
    plt.title("Profit by Region")
    plt.xlabel("Region")
    plt.ylabel("Profit")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "region_profit.png", dpi=200)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    df = load_data()
    print_kpis(df)
    save_monthly_revenue_chart(df)
    save_category_revenue_chart(df)
    save_region_profit_chart(df)
    print()
    print(f"Charts saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
