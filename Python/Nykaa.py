# ============================================================
# NYKAA E-COMMERCE DATA ANALYTICS
# ============================================================
# Project: Nykaa Analysis
# Dataset: 5,000 rows
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------------------

# ============================================================
# PROJECT PATHS
# ============================================================

# Project root = D:\Nykaa Analysis
BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_DIR = BASE_DIR / "Dataset"
PYTHON_DIR = BASE_DIR / "Python"
EXCEL_DIR = BASE_DIR / "Excel"

# Create output folder automatically if it does not exist
EXCEL_DIR.mkdir(parents=True, exist_ok=True)

# Dataset path
file_path = DATASET_DIR / "Nykaa.csv"

# Load dataset
df = pd.read_csv(file_path)

print("=" * 60)
print("NYKAA DATA ANALYTICS PROJECT")
print("=" * 60)

print("\nDataset loaded successfully!")

# ------------------------------------------------------------
# 2. BASIC DATA INFORMATION
# ------------------------------------------------------------

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- LAST 5 ROWS ---")
print(df.tail())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- DATASET INFO ---")
print(df.info())

# ------------------------------------------------------------
# 3. DATA CLEANING
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Convert date
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Check duplicate rows
print("\n--- DUPLICATE ROWS ---")
print("Duplicate rows:", df.duplicated().sum())

# Check duplicate Order IDs
print("\n--- DUPLICATE ORDER IDs ---")
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows where important fields are missing
important_columns = [
    "Order_ID",
    "Order_Date",
    "Customer_ID",
    "Category",
    "Brand",
    "Quantity",
    "Selling_Price",
    "Order_Status"
]

df = df.dropna(subset=important_columns)

# ------------------------------------------------------------
# 4. FEATURE ENGINEERING
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# Year
df["Year"] = df["Order_Date"].dt.year

# Month number
df["Month"] = df["Order_Date"].dt.month

# Month name
df["Month_Name"] = df["Order_Date"].dt.strftime("%b")

# Month-Year
df["Month_Year"] = df["Order_Date"].dt.to_period("M").astype(str)

# Quarter
df["Quarter"] = "Q" + df["Order_Date"].dt.quarter.astype(str)

# Discount amount
df["Discount_Amount"] = (
    (df["MRP"] - df["Selling_Price"])
    * df["Quantity"]
)

# Sales amount verification
df["Calculated_Sales"] = (
    df["Quantity"] * df["Selling_Price"]
)

# Return flag
df["Return_Flag"] = np.where(
    df["Order_Status"] == "Returned",
    "Yes",
    "No"
)

# Cancel flag
df["Cancel_Flag"] = np.where(
    df["Order_Status"] == "Cancelled",
    "Yes",
    "No"
)

# ------------------------------------------------------------
# 5. DATASET SUMMARY
# ------------------------------------------------------------

print("\n--- CLEANED DATASET SHAPE ---")
print(df.shape)

print("\n--- UNIQUE VALUES ---")

print("Unique Orders:",
      df["Order_ID"].nunique())

print("Unique Customers:",
      df["Customer_ID"].nunique())

print("Unique Products:",
      df["Product_ID"].nunique())

print("Unique Brands:",
      df["Brand"].nunique())

print("Unique Categories:",
      df["Category"].nunique())

print("Unique States:",
      df["State"].nunique())

# ------------------------------------------------------------
# 6. KEY BUSINESS KPIs
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("KEY BUSINESS KPIs")
print("=" * 60)

total_sales = df["Sales_Amount"].sum()

total_orders = df["Order_ID"].nunique()

total_customers = df["Customer_ID"].nunique()

total_units = df["Quantity"].sum()

average_order_value = (
    total_sales / total_orders
)

average_rating = df["Rating"].mean()

returned_orders = (
    df["Order_Status"] == "Returned"
).sum()

return_rate = (
    returned_orders / total_orders
) * 100

cancelled_orders = (
    df["Order_Status"] == "Cancelled"
).sum()

cancel_rate = (
    cancelled_orders / total_orders
) * 100

print(f"\nTotal Sales       : ₹{total_sales:,.2f}")
print(f"Total Orders      : {total_orders:,}")
print(f"Total Customers   : {total_customers:,}")
print(f"Units Sold        : {total_units:,}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")
print(f"Average Rating    : {average_rating:.2f}")
print(f"Return Rate       : {return_rate:.2f}%")
print(f"Cancel Rate       : {cancel_rate:.2f}%")

# ------------------------------------------------------------
# 7. SALES BY CATEGORY
# ------------------------------------------------------------

category_sales = (
    df.groupby("Category")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("SALES BY CATEGORY")
print("=" * 60)

print(category_sales)

# ------------------------------------------------------------
# 8. SALES BY BRAND
# ------------------------------------------------------------

brand_sales = (
    df.groupby("Brand")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("SALES BY BRAND")
print("=" * 60)

print(brand_sales)

# Top 10 brands
top_10_brands = brand_sales.head(10)

print("\n--- TOP 10 BRANDS ---")
print(top_10_brands)

# ------------------------------------------------------------
# 9. SALES BY STATE
# ------------------------------------------------------------

state_sales = (
    df.groupby("State")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("SALES BY STATE")
print("=" * 60)

print(state_sales)

# ------------------------------------------------------------
# 10. SALES BY CITY
# ------------------------------------------------------------

city_sales = (
    df.groupby("City")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("TOP CITIES BY SALES")
print("=" * 60)

print(city_sales.head(10))

# ------------------------------------------------------------
# 11. MONTHLY SALES
# ------------------------------------------------------------

monthly_sales = (
    df.groupby("Month_Year")["Sales_Amount"]
    .sum()
    .reset_index()
)

print("\n" + "=" * 60)
print("MONTHLY SALES")
print("=" * 60)

print(monthly_sales)

# ------------------------------------------------------------
# 12. MONTHLY ORDERS
# ------------------------------------------------------------

monthly_orders = (
    df.groupby("Month_Year")["Order_ID"]
    .nunique()
    .reset_index(name="Orders")
)

print("\n--- MONTHLY ORDERS ---")
print(monthly_orders)

# ------------------------------------------------------------
# 13. SALES BY QUARTER
# ------------------------------------------------------------

quarter_sales = (
    df.groupby("Quarter")["Sales_Amount"]
    .sum()
    .reindex(["Q1", "Q2", "Q3", "Q4"])
)

print("\n" + "=" * 60)
print("QUARTERLY SALES")
print("=" * 60)

print(quarter_sales)

# ------------------------------------------------------------
# 14. PAYMENT METHOD ANALYSIS
# ------------------------------------------------------------

payment_analysis = (
    df.groupby("Payment_Method")
    .agg(
        Orders=("Order_ID", "nunique"),
        Sales=("Sales_Amount", "sum")
    )
    .sort_values("Sales", ascending=False)
)

print("\n" + "=" * 60)
print("PAYMENT METHOD ANALYSIS")
print("=" * 60)

print(payment_analysis)

# ------------------------------------------------------------
# 15. ORDER STATUS ANALYSIS
# ------------------------------------------------------------

order_status = (
    df["Order_Status"]
    .value_counts()
)

print("\n" + "=" * 60)
print("ORDER STATUS")
print("=" * 60)

print(order_status)

# ------------------------------------------------------------
# 16. GENDER ANALYSIS
# ------------------------------------------------------------

gender_sales = (
    df.groupby("Gender")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("SALES BY GENDER")
print("=" * 60)

print(gender_sales)

# ------------------------------------------------------------
# 17. AGE GROUP ANALYSIS
# ------------------------------------------------------------

df["Age_Group"] = pd.cut(
    df["Customer_Age"],
    bins=[17, 24, 34, 44, 54, 100],
    labels=[
        "18-24",
        "25-34",
        "35-44",
        "45-54",
        "55+"
    ]
)

age_group_sales = (
    df.groupby("Age_Group", observed=False)["Sales_Amount"]
    .sum()
)

print("\n" + "=" * 60)
print("SALES BY AGE GROUP")
print("=" * 60)

print(age_group_sales)

# ------------------------------------------------------------
# 18. TOP PRODUCTS
# ------------------------------------------------------------

product_sales = (
    df.groupby(
        ["Product_ID", "Product_Name"]
    )["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("TOP 10 PRODUCTS")
print("=" * 60)

print(product_sales.head(10))

# ------------------------------------------------------------
# 19. CATEGORY + BRAND ANALYSIS
# ------------------------------------------------------------

category_brand_sales = (
    df.groupby(
        ["Category", "Brand"]
    )["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n" + "=" * 60)
print("TOP CATEGORY + BRAND COMBINATIONS")
print("=" * 60)

print(category_brand_sales.head(15))

# ------------------------------------------------------------
# 20. DISCOUNT ANALYSIS
# ------------------------------------------------------------

discount_analysis = (
    df.groupby("Discount_Percent")
    .agg(
        Orders=("Order_ID", "nunique"),
        Sales=("Sales_Amount", "sum")
    )
    .sort_index()
)

print("\n" + "=" * 60)
print("DISCOUNT ANALYSIS")
print("=" * 60)

print(discount_analysis)

# ------------------------------------------------------------
# 21. COUPON ANALYSIS
# ------------------------------------------------------------

coupon_analysis = (
    df.groupby("Coupon_Used")
    .agg(
        Orders=("Order_ID", "nunique"),
        Sales=("Sales_Amount", "sum"),
        Average_Order_Value=("Sales_Amount", "mean")
    )
)

print("\n" + "=" * 60)
print("COUPON ANALYSIS")
print("=" * 60)

print(coupon_analysis)

# ------------------------------------------------------------
# 22. RATING ANALYSIS
# ------------------------------------------------------------

rating_analysis = (
    df.groupby("Rating")["Sales_Amount"]
    .sum()
    .sort_index()
)

print("\n" + "=" * 60)
print("RATING ANALYSIS")
print("=" * 60)

print(rating_analysis)

# ------------------------------------------------------------
# 23. DELIVERY ANALYSIS
# ------------------------------------------------------------

delivery_analysis = (
    df.groupby("Delivery_Days")
    .agg(
        Orders=("Order_ID", "nunique"),
        Sales=("Sales_Amount", "sum")
    )
    .sort_index()
)

print("\n" + "=" * 60)
print("DELIVERY ANALYSIS")
print("=" * 60)

print(delivery_analysis)

# ------------------------------------------------------------
# 24. CUSTOMER ANALYSIS
# ------------------------------------------------------------

customer_analysis = (
    df.groupby("Customer_ID")
    .agg(
        Total_Orders=("Order_ID", "nunique"),
        Total_Sales=("Sales_Amount", "sum"),
        Total_Units=("Quantity", "sum"),
        Average_Rating=("Rating", "mean")
    )
    .sort_values(
        "Total_Sales",
        ascending=False
    )
)

print("\n" + "=" * 60)
print("TOP 10 CUSTOMERS BY SALES")
print("=" * 60)

print(customer_analysis.head(10))

# ------------------------------------------------------------
# 25. VISUALIZATION SETTINGS
# ------------------------------------------------------------

sns.set_theme(
    style="whitegrid",
    font_scale=1.0
)

# ------------------------------------------------------------
# 26. MONTHLY SALES CHART
# ------------------------------------------------------------

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["Month_Year"],
    monthly_sales["Sales_Amount"],
    marker="o",
    linewidth=2
)

plt.title(
    "Nykaa Monthly Sales Trend",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Month")
plt.ylabel("Sales Amount (₹)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 27. CATEGORY SALES CHART
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

category_sales.sort_values().plot(
    kind="barh"
)

plt.title(
    "Nykaa Sales by Category",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Sales Amount (₹)")
plt.ylabel("Category")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 28. TOP 10 BRANDS CHART
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

top_10_brands.sort_values().plot(
    kind="barh"
)

plt.title(
    "Top 10 Nykaa Brands by Sales",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Sales Amount (₹)")
plt.ylabel("Brand")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 29. STATE SALES CHART
# ------------------------------------------------------------

plt.figure(figsize=(12, 6))

state_sales.head(10).sort_values().plot(
    kind="barh"
)

plt.title(
    "Top 10 States by Sales",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Sales Amount (₹)")
plt.ylabel("State")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 30. ORDER STATUS CHART
# ------------------------------------------------------------

plt.figure(figsize=(8, 8))

order_status.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Nykaa Order Status Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 31. PAYMENT METHOD CHART
# ------------------------------------------------------------

plt.figure(figsize=(8, 8))

df["Payment_Method"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title(
    "Nykaa Payment Method Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.ylabel("")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 32. RATING VS SALES
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Rating",
    y="Sales_Amount",
    size="Quantity",
    alpha=0.5
)

plt.title(
    "Customer Rating vs Sales",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Customer Rating")
plt.ylabel("Sales Amount (₹)")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 33. DISCOUNT VS SALES
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Discount_Percent",
    y="Sales_Amount",
    alpha=0.5
)

plt.title(
    "Discount Percentage vs Sales",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Discount Percentage")
plt.ylabel("Sales Amount (₹)")

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 34. CATEGORY + GENDER ANALYSIS
# ------------------------------------------------------------

category_gender = pd.pivot_table(
    df,
    values="Sales_Amount",
    index="Category",
    columns="Gender",
    aggfunc="sum",
    fill_value=0
)

print("\n" + "=" * 60)
print("CATEGORY + GENDER SALES")
print("=" * 60)

print(category_gender)

category_gender.plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title(
    "Category Sales by Gender",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Category")
plt.ylabel("Sales Amount (₹)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# ------------------------------------------------------------
# 35. CREATE KPI DATAFRAME
# ------------------------------------------------------------

kpi_data = pd.DataFrame({
    "KPI": [
        "Total Sales",
        "Total Orders",
        "Total Customers",
        "Units Sold",
        "Average Order Value",
        "Average Rating",
        "Return Rate",
        "Cancel Rate"
    ],
    "Value": [
        total_sales,
        total_orders,
        total_customers,
        total_units,
        average_order_value,
        average_rating,
        return_rate,
        cancel_rate
    ]
})

print("\n" + "=" * 60)
print("KPI SUMMARY")
print("=" * 60)

print(kpi_data)

# ------------------------------------------------------------
# 36. EXPORT ANALYSIS RESULTS TO EXCEL
# ------------------------------------------------------------

output_file = EXCEL_DIR / "Nykaa_Python_Analysis.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Cleaned_Data",
        index=False
    )

    kpi_data.to_excel(
        writer,
        sheet_name="KPI",
        index=False
    )

    monthly_sales.to_excel(
        writer,
        sheet_name="Monthly_Sales",
        index=False
    )

    category_sales.to_excel(
        writer,
        sheet_name="Category_Sales"
    )

    top_10_brands.to_excel(
        writer,
        sheet_name="Top_Brands"
    )

    state_sales.to_excel(
        writer,
        sheet_name="State_Sales"
    )

    payment_analysis.to_excel(
        writer,
        sheet_name="Payment_Analysis"
    )

    customer_analysis.head(100).to_excel(
        writer,
        sheet_name="Top_Customers"
    )

print("\nExcel analysis file created successfully!")

# ------------------------------------------------------------
# 37. EXPORT CLEANED CSV
# ------------------------------------------------------------

cleaned_csv = DATASET_DIR / "Nykaa_Cleaned.csv"

df.to_csv(
    cleaned_csv,
    index=False
)

print("Cleaned CSV created successfully!")

# ------------------------------------------------------------
# 38. FINAL PROJECT SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("PROJECT COMPLETED")
print("=" * 60)

print(f"""
Total Sales        : ₹{total_sales:,.2f}
Total Orders       : {total_orders:,}
Total Customers    : {total_customers:,}
Units Sold         : {total_units:,}
Average Order Value: ₹{average_order_value:,.2f}
Average Rating     : {average_rating:.2f}
Return Rate        : {return_rate:.2f}%
Cancel Rate        : {cancel_rate:.2f}%

Top Category       : {category_sales.index[0]}
Top Brand          : {brand_sales.index[0]}
Top State          : {state_sales.index[0]}
Top Payment Method : {payment_analysis.index[0]}
""")

print("=" * 60)
print("Nykaa Python Analysis Finished!")
print("=" * 60)