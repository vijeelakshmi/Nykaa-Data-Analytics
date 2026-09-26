# 🛍️ Nykaa Data Analytics Project

## 📌 Project Overview

This project analyzes **5,000 Nykaa-style e-commerce transactions** to uncover insights into sales performance, customer behavior, product performance, discounts, payments, and order trends.

The project uses **Excel, SQL Server, Python, and Tableau** to perform end-to-end data cleaning, analysis, visualization, and business reporting.

The final output is an interactive **Nykaa-style Tableau Overview Dashboard** with KPIs, charts, and filters.

---

## 🎯 Objectives

* Analyze overall sales and order performance
* Identify top-performing categories and brands
* Understand customer purchasing behavior
* Analyze sales across states and cities
* Evaluate payment methods and order statuses
* Analyze discounts and coupon usage
* Track monthly sales trends
* Identify high-value customers
* Analyze product ratings and sales
* Build an interactive business dashboard

---

## 🛠️ Tools & Technologies

| Tool           | Purpose                                       |
| -------------- | --------------------------------------------- |
| **Excel**      | Data cleaning, transformation & PivotTables   |
| **SQL Server** | Data validation, querying & business analysis |
| **Python**     | Data cleaning, analysis & visualization       |
| **Pandas**     | Data manipulation                             |
| **NumPy**      | Numerical analysis                            |
| **Matplotlib** | Data visualization                            |
| **Tableau**    | Interactive dashboard & business reporting    |
| **GitHub**     | Project documentation & portfolio             |

---

## 📂 Project Structure

```text
Nykaa-Analysis/
│
├── Dataset/
│   └── Nykaa_Analysis.csv
│
├── SQL/
│   └── Nykaa_Analysis.sql
│
├── Tableau/
│   └── Nykaa_Analysis.twbx
│
├── Excel/
│   └── Nykaa_Analysis.xlsx
│
└── Python/
    └── Nykaa_Analysis.py
```

---

## 📊 Dataset

The dataset contains **5,000 transaction records** with information related to:

* Order details
* Customer details
* Product details
* Category & sub-category
* Brand
* Location
* Quantity
* MRP
* Discount
* Selling price
* Payment method
* Order status
* Ratings
* Reviews
* Delivery time
* Coupon usage
* Sales amount

### Key Columns

```text
Order_ID
Order_Date
Customer_ID
Product_ID
Product_Name
Customer_Age
Gender
State
City
Category
Sub_Category
Brand
Quantity
MRP
Discount_Percent
Selling_Price
Payment_Method
Order_Status
Rating
Review_Count
Delivery_Days
Coupon_Used
Sales_Amount
```

---

# 🔍 Analysis Performed

## 📈 Sales Analysis

* Total Sales
* Monthly Sales
* Sales by Category
* Sales by Sub-Category
* Sales by Brand
* Sales by Product
* Sales by State
* Sales by City

## 👥 Customer Analysis

* Total Customers
* Customer purchase behavior
* Top customers by sales
* Customer Average Order Value
* Customer age-group analysis
* Gender-wise sales

## 🛒 Product Analysis

* Top 10 brands
* Top 10 products
* Category performance
* Product ratings
* Rating vs sales relationship

## 💳 Transaction Analysis

* Payment method performance
* Order status
* Coupon usage
* Discount analysis
* Delivery performance

---

# 🗄️ SQL Server Analysis

SQL Server was used to validate and analyze the dataset.

Key SQL analysis includes:

```text
✓ Data validation
✓ Duplicate checking
✓ Missing-value analysis
✓ Total sales
✓ Total orders
✓ Total customers
✓ Units sold
✓ Average Order Value
✓ Return rate
✓ Cancellation rate
✓ Monthly sales
✓ Category performance
✓ Brand performance
✓ State performance
✓ Customer analysis
✓ Coupon analysis
✓ Discount analysis
✓ Delivery analysis
✓ Customer segmentation
```

---

# 🐍 Python Analysis

Python was used for data cleaning, transformation, analysis, and visualization.

### Libraries

```python
pandas
numpy
matplotlib
```

### Python workflow

```text
Load Dataset
     ↓
Data Cleaning
     ↓
Data Validation
     ↓
Feature Engineering
     ↓
KPI Calculation
     ↓
Business Analysis
     ↓
Visualization
     ↓
Export Results
```

Generated analysis includes:

* Monthly sales trend
* Category sales
* Top brands
* Top states
* Payment methods
* Order status
* Rating vs sales

---

# 📊 Excel Analysis

Excel was used for:

* Data cleaning
* Data validation
* Calculated columns
* PivotTables
* KPI analysis
* Exploratory analysis

### Calculated fields include

```text
Year
Month
Month Name
Quarter
Return Flag
Discount Amount
Sales Amount
```

---

# 📊 Tableau Dashboard

The final Tableau dashboard provides a single **Overview Dashboard** designed with a Nykaa-inspired visual theme.

### Dashboard KPIs

```text
💰 Total Sales
🛒 Total Orders
👥 Total Customers
📦 Units Sold
💳 Average Order Value
↩️ Return Rate
```

### Dashboard Visualizations

```text
📈 Monthly Sales Trend
📊 Sales by Category
🏷️ Top 10 Brands
🗺️ Sales by State
💳 Payment Method
📦 Order Status
👥 Gender Analysis
⭐ Rating vs Sales
```

### Interactive Filters

Users can filter the dashboard by:

```text
Order Date
State
City
Category
Sub-Category
Brand
Gender
Payment Method
Order Status
Coupon Used
```

---

# 💡 Business Insights

The analysis is designed to help answer questions such as:

* Which categories generate the highest sales?
* Which brands contribute the most revenue?
* Which states have the strongest sales performance?
* How do monthly sales change over time?
* Which payment methods are most frequently used?
* What percentage of orders are returned?
* Which customers generate the highest sales?
* Does discounting affect sales performance?
* How does product rating relate to sales?
* Which customer age groups contribute the most revenue?

---

# 📌 Key Business Impact

The analysis can be used to identify:

* **Revenue concentration** across categories, brands, and regions
* **Performance gaps** between high- and low-performing segments
* **Customer value differences** using order frequency and spending
* **Discount and coupon patterns** that can support promotional decisions
* **Return and cancellation patterns** that may highlight operational issues
* **Regional sales variations** for targeted business strategies

> Note: Business-impact percentages should be calculated directly from the dataset rather than estimated or invented.

---

# 🚀 Project Workflow

```text
                 NYKAA DATA ANALYTICS
                         │
          ┌──────────────┼──────────────┐
          ↓              ↓              ↓
       Excel          SQL Server      Python
          │              │              │
          └──────────────┼──────────────┘
                         ↓
                    Data Analysis
                         ↓
                      Tableau
                         ↓
               Interactive Dashboard
                         ↓
                  Business Insights
```

---

# 🎓 Skills Demonstrated

### Data Analytics

* Data Cleaning
* Data Transformation
* Exploratory Data Analysis
* KPI Development
* Business Analysis
* Customer Analysis
* Sales Analysis

### Technical Skills

* Excel
* SQL
* Python
* Pandas
* NumPy
* Matplotlib
* Tableau
* Data Visualization

### Business Skills

* KPI Reporting
* Sales Performance Analysis
* Customer Segmentation
* Product Performance Analysis
* Regional Analysis
* Dashboard Development
* Business Insight Generation

---

# 📸 Dashboard Preview


![Nykaa Tableau Dashboard](Dashboard.png)

---

# ▶️ How to Use

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Open the dataset

```text
Dataset/Nykaa_Analysis.csv
```

### 3. Run SQL analysis

Open:

```text
SQL/Nykaa_Analysis.sql
```

in **SQL Server Management Studio (SSMS)**.

### 4. Run Python analysis

Install the required libraries:

```bash
pip install pandas numpy matplotlib openpyxl
```

Then run:

```bash
python Python/Nykaa_Analysis.py
```

### 5. Open the Tableau dashboard

Open:

```text
Tableau/Nykaa_Analysis.twbx
```

---

# 👩‍💻 Author

**Vijayalakshmi R**

Data Analytics Portfolio Project

---

⭐ If you find this project useful, consider giving the repository a star!
