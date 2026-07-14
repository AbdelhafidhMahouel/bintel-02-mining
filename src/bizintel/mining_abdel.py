"""mining_abdel.py - custom Business Intelligence project.

A customized project for exploring and mining smart sales data.

Author: Abdelhafidh Mahouel
Date: 2026-07

Process:
    - Load raw CSV data files.
    - Inspect each dataset.
    - Check basic data quality.
    - Summarize numeric columns.
    - Calculate executive sales KPIs.
    - Analyze sales by region.
    - Analyze sales by product category.
    - Identify the top five products by revenue.
    - Identify the top five customers by revenue.
    - Visualize product price distribution.
    - Visualize monthly sales trends.
    - Visualize regional, category, product, and customer performance.
    - Log important business findings.

Data Source:
- data/raw/customers_data.csv
- data/raw/products_data.csv
- data/raw/sales_data.csv

Terminal command to run this file from the root project folder:

uv run python -m bizintel.mining_abdel
"""

# === DECLARE IMPORTS ===

from pathlib import Path
from typing import Final

from datafun_toolkit.logger import log_path
import matplotlib.pyplot as plt
import pandas as pd

from bizintel.utils_data import (
    check_quality,
    inspect_basic,
    load_data,
    summarize_numeric,
)
from bizintel.utils_logger import LOG, log_header
from bizintel.utils_viz import plot_bar, plot_line

# === DECLARE GLOBAL CONSTANTS AND CONFIGURATION ===

DATA_RAW: Final[Path] = Path("data/raw")

CUSTOMERS_FILE: Final[Path] = DATA_RAW / "customers_data.csv"
PRODUCTS_FILE: Final[Path] = DATA_RAW / "products_data.csv"
SALES_FILE: Final[Path] = DATA_RAW / "sales_data.csv"


# === SECTION 1: PREPARE DATA ===


def prepare_sales_data(df_sales: pd.DataFrame) -> pd.DataFrame:
    """Prepare the sales data for analysis.

    Args:
        df_sales: Raw sales DataFrame.

    Returns:
        A cleaned copy of the sales DataFrame.
    """
    LOG.info("Preparing sales data for analysis")

    df = df_sales.copy()

    df["SaleDate"] = pd.to_datetime(df["SaleDate"], errors="coerce")
    df["SaleAmount"] = pd.to_numeric(df["SaleAmount"], errors="coerce")

    invalid_dates: int = int(df["SaleDate"].isna().sum())
    invalid_amounts: int = int(df["SaleAmount"].isna().sum())

    LOG.info(f"  Invalid or missing sale dates: {invalid_dates}")
    LOG.info(f"  Invalid or missing sale amounts: {invalid_amounts}")

    df = df.dropna(subset=["SaleDate", "SaleAmount"])

    LOG.info(f"  Valid sales records available: {len(df)}")

    return df


# === SECTION 2: EXECUTIVE KPI SUMMARY ===


def log_executive_kpis(df_sales: pd.DataFrame) -> None:
    """Calculate and log important executive sales KPIs.

    Args:
        df_sales: Prepared sales DataFrame.

    Returns:
        None.
    """
    LOG.info("========================")
    LOG.info("EXECUTIVE KPI SUMMARY")
    LOG.info("========================")

    total_revenue: float = float(df_sales["SaleAmount"].sum())
    average_sale: float = float(df_sales["SaleAmount"].mean())
    median_sale: float = float(df_sales["SaleAmount"].median())
    highest_sale: float = float(df_sales["SaleAmount"].max())
    lowest_sale: float = float(df_sales["SaleAmount"].min())
    total_transactions: int = int(df_sales["TransactionID"].nunique())
    total_customers: int = int(df_sales["CustomerID"].nunique())
    total_products: int = int(df_sales["ProductID"].nunique())

    LOG.info(f"Total revenue:          ${total_revenue:,.2f}")
    LOG.info(f"Average transaction:    ${average_sale:,.2f}")
    LOG.info(f"Median transaction:     ${median_sale:,.2f}")
    LOG.info(f"Highest transaction:    ${highest_sale:,.2f}")
    LOG.info(f"Lowest transaction:     ${lowest_sale:,.2f}")
    LOG.info(f"Total transactions:     {total_transactions:,}")
    LOG.info(f"Active customers:       {total_customers:,}")
    LOG.info(f"Products sold:          {total_products:,}")
    LOG.info("========================")


# === SECTION 3: PRODUCT PRICE DISTRIBUTION ===


def plot_price_distribution(df_products: pd.DataFrame) -> None:
    """Plot a histogram of product unit prices.

    Args:
        df_products: Products DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting product price distribution")

    prices: pd.Series = pd.Series(
        pd.to_numeric(df_products["UnitPrice"], errors="coerce")
    )

    _, ax = plt.subplots(figsize=(10, 6))

    ax.hist(
        prices.dropna(),
        bins=10,
        color="steelblue",
        edgecolor="white",
    )

    average_price: float = float(prices.mean())

    ax.axvline(
        average_price,
        color="darkred",
        linestyle="--",
        linewidth=2,
        label=f"Average price: ${average_price:,.2f}",
    )

    ax.set_title("Product Price Distribution (CLOSE chart to continue)")
    ax.set_xlabel("Unit Price ($)")
    ax.set_ylabel("Number of Products")
    ax.legend()

    plt.tight_layout()

    LOG.info(f"  Average product price: ${average_price:,.2f}")
    LOG.info("Product price distribution chart created")


# === SECTION 4: MONTHLY SALES TREND ===


def calculate_monthly_sales(df_sales: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales by month.

    Args:
        df_sales: Prepared sales DataFrame.

    Returns:
        DataFrame with YearMonth and SaleAmount columns.
    """
    LOG.info("Calculating monthly sales totals")

    df = df_sales.copy()
    df["YearMonth"] = df["SaleDate"].dt.to_period("M")

    grouped: pd.Series = pd.Series(df.groupby("YearMonth")["SaleAmount"].sum())

    df_monthly: pd.DataFrame = grouped.reset_index()
    df_monthly["YearMonth"] = df_monthly["YearMonth"].astype(str)
    df_monthly = df_monthly.sort_values("YearMonth")

    top_month_row = df_monthly.loc[df_monthly["SaleAmount"].idxmax()]
    lowest_month_row = df_monthly.loc[df_monthly["SaleAmount"].idxmin()]

    LOG.info(
        f"  Best-performing month: {top_month_row['YearMonth']} "
        f"(${float(top_month_row['SaleAmount']):,.2f})"
    )

    LOG.info(
        f"  Lowest-performing month: {lowest_month_row['YearMonth']} "
        f"(${float(lowest_month_row['SaleAmount']):,.2f})"
    )

    return df_monthly


def plot_sales_trend(df_monthly: pd.DataFrame) -> None:
    """Plot monthly sales performance.

    Args:
        df_monthly: Monthly sales DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting monthly sales trend")

    plot_line(
        df=df_monthly,
        x="YearMonth",
        y="SaleAmount",
        title="Monthly Sales Performance",
        xlabel="Month",
        ylabel="Total Sales Amount ($)",
    )

    LOG.info("Monthly sales trend chart created")


# === SECTION 5: SALES BY REGION ===


def calculate_sales_by_region(
    df_customers: pd.DataFrame,
    df_sales: pd.DataFrame,
) -> pd.DataFrame:
    """Calculate total revenue by customer region.

    Args:
        df_customers: Customers DataFrame.
        df_sales: Prepared sales DataFrame.

    Returns:
        DataFrame containing regional sales results.
    """
    LOG.info("Calculating sales by region")

    df_customers_clean = df_customers.copy()

    df_customers_clean["Region"] = (
        df_customers_clean["Region"].astype(str).str.strip().str.title()
    )

    df_merged: pd.DataFrame = df_sales.merge(
        df_customers_clean[["CustomerID", "Region"]],
        on="CustomerID",
        how="left",
    )

    df_merged["Region"] = df_merged["Region"].fillna("Unknown")

    df_region: pd.DataFrame = (
        df_merged.groupby("Region", as_index=False)["SaleAmount"]
        .sum()
        .sort_values("SaleAmount", ascending=False)
    )

    total_revenue: float = float(df_region["SaleAmount"].sum())

    df_region["RevenueShare"] = df_region["SaleAmount"] / total_revenue * 100

    top_region = df_region.iloc[0]
    lowest_region = df_region.iloc[-1]

    LOG.info(
        f"  Top region: {top_region['Region']} "
        f"(${float(top_region['SaleAmount']):,.2f}, "
        f"{float(top_region['RevenueShare']):.2f}% of revenue)"
    )

    LOG.info(
        f"  Lowest region: {lowest_region['Region']} "
        f"(${float(lowest_region['SaleAmount']):,.2f}, "
        f"{float(lowest_region['RevenueShare']):.2f}% of revenue)"
    )

    return df_region


def plot_sales_by_region(df_region: pd.DataFrame) -> None:
    """Plot total revenue by region.

    Args:
        df_region: Regional sales DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting sales by region")

    plot_bar(
        df=df_region,
        x="Region",
        y="SaleAmount",
        title="Total Revenue by Customer Region",
        xlabel="Region",
        ylabel="Total Revenue ($)",
        palette="Blues_d",
    )

    LOG.info("Regional sales chart created")


# === SECTION 6: SALES BY PRODUCT CATEGORY ===


def calculate_sales_by_category(
    df_products: pd.DataFrame,
    df_sales: pd.DataFrame,
) -> pd.DataFrame:
    """Calculate total revenue by product category.

    Args:
        df_products: Products DataFrame.
        df_sales: Prepared sales DataFrame.

    Returns:
        DataFrame containing category sales results.
    """
    LOG.info("Calculating sales by product category")

    df_products_clean = df_products.copy()

    df_products_clean["Category"] = (
        df_products_clean["Category"].astype(str).str.strip().str.title()
    )

    df_merged: pd.DataFrame = df_sales.merge(
        df_products_clean[["ProductID", "Category"]],
        on="ProductID",
        how="left",
    )

    df_merged["Category"] = df_merged["Category"].fillna("Unknown")

    df_category: pd.DataFrame = (
        df_merged.groupby("Category", as_index=False)["SaleAmount"]
        .sum()
        .sort_values("SaleAmount", ascending=False)
    )

    total_revenue: float = float(df_category["SaleAmount"].sum())

    df_category["RevenueShare"] = df_category["SaleAmount"] / total_revenue * 100

    top_category = df_category.iloc[0]

    LOG.info(
        f"  Top category: {top_category['Category']} "
        f"(${float(top_category['SaleAmount']):,.2f}, "
        f"{float(top_category['RevenueShare']):.2f}% of revenue)"
    )

    return df_category


def plot_sales_by_category(df_category: pd.DataFrame) -> None:
    """Plot revenue by product category.

    Args:
        df_category: Product-category sales DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting sales by product category")

    plot_bar(
        df=df_category,
        x="Category",
        y="SaleAmount",
        title="Total Revenue by Product Category",
        xlabel="Product Category",
        ylabel="Total Revenue ($)",
        palette="Greens_d",
    )

    LOG.info("Product-category sales chart created")


# === SECTION 7: TOP PRODUCTS ===


def calculate_top_products(
    df_products: pd.DataFrame,
    df_sales: pd.DataFrame,
    top_n: int = 5,
) -> pd.DataFrame:
    """Identify the top products by sales revenue.

    Args:
        df_products: Products DataFrame.
        df_sales: Prepared sales DataFrame.
        top_n: Number of top products to return.

    Returns:
        DataFrame containing the highest-revenue products.
    """
    LOG.info(f"Calculating top {top_n} products by revenue")

    df_merged: pd.DataFrame = df_sales.merge(
        df_products[["ProductID", "ProductName", "Category"]],
        on="ProductID",
        how="left",
    )

    df_products_sales: pd.DataFrame = (
        df_merged.groupby(
            ["ProductID", "ProductName", "Category"],
            as_index=False,
        )
        .agg(
            TotalRevenue=("SaleAmount", "sum"),
            TransactionCount=("TransactionID", "count"),
        )
        .sort_values("TotalRevenue", ascending=False)
        .head(top_n)
    )

    LOG.info("Top products by revenue:")

    for _, row in df_products_sales.iterrows():
        LOG.info(
            f"  {row['ProductName']}: "
            f"${float(row['TotalRevenue']):,.2f} "
            f"from {int(row['TransactionCount'])} transactions"
        )

    return df_products_sales


def plot_top_products(df_top_products: pd.DataFrame) -> None:
    """Plot the top products by total revenue.

    Args:
        df_top_products: Top-products DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting top products by revenue")

    plot_bar(
        df=df_top_products,
        x="ProductName",
        y="TotalRevenue",
        title="Top 5 Products by Revenue",
        xlabel="Product",
        ylabel="Total Revenue ($)",
        palette="Purples_d",
    )

    LOG.info("Top-products chart created")


# === SECTION 8: TOP CUSTOMERS ===


def calculate_top_customers(
    df_customers: pd.DataFrame,
    df_sales: pd.DataFrame,
    top_n: int = 5,
) -> pd.DataFrame:
    """Identify the top customers by sales revenue.

    Args:
        df_customers: Customers DataFrame.
        df_sales: Prepared sales DataFrame.
        top_n: Number of customers to return.

    Returns:
        DataFrame containing the highest-value customers.
    """
    LOG.info(f"Calculating top {top_n} customers by revenue")

    df_merged: pd.DataFrame = df_sales.merge(
        df_customers[["CustomerID", "Name", "Region"]],
        on="CustomerID",
        how="left",
    )

    df_customer_sales: pd.DataFrame = (
        df_merged.groupby(
            ["CustomerID", "Name", "Region"],
            as_index=False,
        )
        .agg(
            TotalRevenue=("SaleAmount", "sum"),
            TransactionCount=("TransactionID", "count"),
            AverageTransaction=("SaleAmount", "mean"),
        )
        .sort_values("TotalRevenue", ascending=False)
        .head(top_n)
    )

    LOG.info("Top customers by revenue:")

    for _, row in df_customer_sales.iterrows():
        LOG.info(
            f"  {row['Name']} ({row['Region']}): "
            f"${float(row['TotalRevenue']):,.2f} "
            f"from {int(row['TransactionCount'])} transactions"
        )

    return df_customer_sales


def plot_top_customers(df_top_customers: pd.DataFrame) -> None:
    """Plot the top customers by total revenue.

    Args:
        df_top_customers: Top-customers DataFrame.

    Returns:
        None.
    """
    LOG.info("Plotting top customers by revenue")

    plot_bar(
        df=df_top_customers,
        x="Name",
        y="TotalRevenue",
        title="Top 5 Customers by Revenue",
        xlabel="Customer",
        ylabel="Total Revenue ($)",
        palette="Oranges_d",
    )

    LOG.info("Top-customers chart created")


# === SECTION 9: DATASET SUMMARY ===


def summarize_datasets(
    df_customers: pd.DataFrame,
    df_products: pd.DataFrame,
    df_sales: pd.DataFrame,
) -> None:
    """Log a summary of the three datasets.

    Args:
        df_customers: Customers DataFrame.
        df_products: Products DataFrame.
        df_sales: Prepared sales DataFrame.

    Returns:
        None.
    """
    LOG.info("========================")
    LOG.info("DATASET SUMMARY")
    LOG.info("========================")

    LOG.info(
        f"Customers: {df_customers.shape[0]} rows, {df_customers.shape[1]} columns"
    )

    LOG.info(f"Products: {df_products.shape[0]} rows, {df_products.shape[1]} columns")

    LOG.info(f"Sales: {df_sales.shape[0]} rows, {df_sales.shape[1]} columns")

    LOG.info("========================")
    LOG.info("BUSINESS INTERPRETATION")
    LOG.info("========================")
    LOG.info(
        "This analysis identifies revenue trends, leading regions, "
        "high-performing product categories, top products, and "
        "high-value customers."
    )
    LOG.info(
        "These insights can support decisions related to inventory, "
        "marketing, customer retention, and regional planning."
    )
    LOG.info("========================")


# === DEFINE THE MAIN FUNCTION ===


def main() -> None:
    """Run the custom Business Intelligence mining workflow."""
    log_header(LOG, "BI")

    LOG.info("========================")
    LOG.info("START CUSTOM ABDEL BI ANALYSIS")
    LOG.info("========================")

    log_path(LOG, "Raw data: ", DATA_RAW)
    log_path(LOG, "Customers:", CUSTOMERS_FILE)
    log_path(LOG, "Products: ", PRODUCTS_FILE)
    log_path(LOG, "Sales:    ", SALES_FILE)

    LOG.info("Loading the three smart sales datasets")
    df_customers = load_data(CUSTOMERS_FILE, "customers")
    df_products = load_data(PRODUCTS_FILE, "products")
    df_sales_raw = load_data(SALES_FILE, "sales")

    LOG.info("Inspecting the structure of each dataset")
    inspect_basic(df_customers, "customers")
    inspect_basic(df_products, "products")
    inspect_basic(df_sales_raw, "sales")

    LOG.info("Checking data quality")
    check_quality(df_customers, "customers")
    check_quality(df_products, "products")
    check_quality(df_sales_raw, "sales")

    LOG.info("Summarizing numeric columns")
    summarize_numeric(df_customers, "customers")
    summarize_numeric(df_products, "products")
    summarize_numeric(df_sales_raw, "sales")

    df_sales = prepare_sales_data(df_sales_raw)

    log_executive_kpis(df_sales)

    df_monthly = calculate_monthly_sales(df_sales)
    df_region = calculate_sales_by_region(df_customers, df_sales)
    df_category = calculate_sales_by_category(df_products, df_sales)

    df_top_products = calculate_top_products(
        df_products,
        df_sales,
        top_n=5,
    )

    df_top_customers = calculate_top_customers(
        df_customers,
        df_sales,
        top_n=5,
    )

    plot_price_distribution(df_products)
    plot_sales_trend(df_monthly)
    plot_sales_by_region(df_region)
    plot_sales_by_category(df_category)
    plot_top_products(df_top_products)
    plot_top_customers(df_top_customers)

    summarize_datasets(
        df_customers,
        df_products,
        df_sales,
    )

    LOG.info("Displaying six Business Intelligence charts")
    LOG.info("Close all chart windows to finish the workflow")

    plt.show()

    LOG.info("========================")
    LOG.info("CUSTOM BI WORKFLOW COMPLETE")
    LOG.info("Executed successfully!")
    LOG.info("========================")


# === CONDITIONAL EXECUTION GUARD ===

if __name__ == "__main__":
    main()
