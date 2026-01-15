# ============================================================
# PROJECT: Quick Commerce Business & Customer Analytics
#
# BUSINESS CONTEXT:
# Quick commerce platforms promise 10–15 minute delivery but
# operate on thin margins. This analysis focuses on identifying
# revenue drivers, customer behavior patterns, and operational
# efficiency across cities and product categories.
#
# ROLE:
# Data Analyst responsible for analyzing order-level data and
# generating actionable business insights.
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Dataset Creation
# -----------------------------
data = {
    "Order_ID": range(1001, 1011),
    "City": [
        "Delhi", "Mumbai", "Bangalore", "Delhi", "Mumbai",
        "Bangalore", "Delhi", "Pune", "Mumbai", "Delhi"
    ],
    "Customer_Type": [
        "New", "Repeat", "Repeat", "New", "Repeat",
        "New", "Repeat", "New", "Repeat", "Repeat"
    ],
    "Order_Value": [350, 420, 300, 500, 380, 260, 450, 310, 390, 480],
    "Delivery_Time_Min": [12, 15, 18, 10, 14, 20, 11, 17, 13, 9],
    "Product_Category": [
        "Grocery", "Grocery", "Fruits", "Snacks",
        "Grocery", "Vegetables", "Snacks", "Grocery",
        "Fruits", "Grocery"
    ],
    "Payment_Mode": ["UPI", "Card", "UPI", "UPI", "Card", "UPI", "Cash", "UPI", "Card", "UPI"],
    "Discount": [20, 30, 10, 40, 20, 0, 25, 15, 30, 35]
}

df = pd.DataFrame(data)

print("\nSample Data:")
print(df.head())

# -----------------------------
# Data Understanding
# -----------------------------
print("\nDataset Shape (Rows, Columns):")
print(df.shape)

print("\nColumn Names:")
print(list(df.columns))

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# -----------------------------
# Data Quality Checks
# -----------------------------
print("\nMissing Values Check:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# -----------------------------
# Feature Engineering
# -----------------------------
# Net revenue after discount is more meaningful for profitability analysis
df["Net_Order_Value"] = df["Order_Value"] - df["Discount"]

print("\nData with Net Order Value:")
print(df[["Order_ID", "City", "Order_Value", "Discount", "Net_Order_Value"]])

# -----------------------------
# Exploratory Data Analysis
# -----------------------------

# City-wise Revenue Analysis
city_revenue = (
    df.groupby("City")["Net_Order_Value"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCity-wise Net Revenue:")
print(city_revenue)

# Customer Type Analysis
customer_revenue = df.groupby("Customer_Type")["Net_Order_Value"].mean()

print("\nAverage Order Value by Customer Type:")
print(customer_revenue)

# Delivery Time Impact
delivery_analysis = df.groupby("Delivery_Time_Min")["Net_Order_Value"].mean()

print("\nDelivery Time vs Average Order Value:")
print(delivery_analysis)

# Product Category Performance
category_revenue = df.groupby("Product_Category")["Net_Order_Value"].sum()

print("\nCategory-wise Revenue:")
print(category_revenue)

# -----------------------------
# Visualization
# -----------------------------
plt.figure(figsize=(8, 5))
city_revenue.plot(kind="bar")
plt.title("City-wise Net Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# -----------------------------
# Key Insights & Recommendations
# -----------------------------
"""
KEY INSIGHTS:
- Metro cities such as Delhi and Mumbai generate the highest revenue.
- Repeat customers show higher average order value compared to new users.
- Faster delivery times (under ~12 minutes) are associated with higher spending.
- Grocery remains the dominant revenue-generating category.
- Discounts boost order volume but reduce net revenue per order.

RECOMMENDATIONS:
- Invest in retention strategies to grow repeat customer base.
- Maintain sub-12-minute delivery standards in high-demand cities.
- Prioritize grocery and daily essentials in inventory planning.
- Optimize discounting strategy based on city-level demand.
"""
