import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Libraries imported successfully!")

file_path = "dataset/online+retail+ii/online_retail_II.xlsx"

df_2009 = pd.read_excel(file_path, sheet_name="Year 2009-2010")
df_2010 = pd.read_excel(file_path, sheet_name="Year 2010-2011")

df = pd.concat([df_2009, df_2010], ignore_index=True)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print(df.head())
print("Dataset Shape:", df.shape)
print("Column Names:")
print(df.columns)
df.info()
print(df.describe())
print("Missing Values:")
print(df.isnull().sum())
# Check duplicate records
print("Duplicate Rows:", df.duplicated().sum())

# Check negative quantities
print("Negative Quantity Rows:", (df["Quantity"] < 0).sum())

# Check zero quantities
print("Zero Quantity Rows:", (df["Quantity"] == 0).sum())

# Check negative prices
print("Negative Price Rows:", (df["Price"] < 0).sum())

# Check zero prices
print("Zero Price Rows:", (df["Price"] == 0).sum())

# Check cancelled invoices
print("Cancelled Invoices:", df["Invoice"].astype(str).str.startswith("C").sum())
# Display duplicate records
print("\nDuplicate Records:")
print(df[df.duplicated()].head())

# Display negative quantity records
print("\nNegative Quantity Records:")
print(df[df["Quantity"] < 0].head())

# Display negative price records
print("\nNegative Price Records:")
print(df[df["Price"] < 0])

# Display zero price records
print("\nZero Price Records:")
print(df[df["Price"] == 0].head())

# Display cancelled invoices
print("\nCancelled Invoice Records:")
print(df[df["Invoice"].astype(str).str.startswith("C")].head())
df = df.drop_duplicates()
# STEP 1: Create a copy of original dataset
df_clean = df.copy()

# STEP 2: Remove duplicate records
df_clean = df_clean.drop_duplicates()

print("Rows after removing duplicates:", df_clean.shape)

# STEP 3: Remove records with missing Description
df_clean = df_clean.dropna(subset=["Description"])

print("Rows after removing missing descriptions:", df_clean.shape)

# STEP 4: Remove negative prices
df_clean = df_clean[df_clean["Price"] >= 0]

print("Rows after removing negative prices:", df_clean.shape)

# STEP 5: Create Sales column
df_clean["Sales"] = df_clean["Quantity"] * df_clean["Price"]

print("Sales column created successfully!")

# STEP 6: Display cleaned dataset
print(df_clean.head())

# STEP 7: Check missing values again
print("\nMissing Values After Cleaning:")
print(df_clean.isnull().sum())
# Create a dataset for completed sales

sales_df = df_clean[
    (df_clean["Quantity"] > 0) &
    (df_clean["Price"] > 0) &
    (~df_clean["Invoice"].astype(str).str.startswith("C"))
].copy()

print("\nCompleted Sales Dataset")
print("Shape:", sales_df.shape)

# Calculate total revenue
total_revenue = sales_df["Sales"].sum()

print("Total Revenue:", round(total_revenue, 2))

# Calculate total orders
total_orders = sales_df["Invoice"].nunique()

print("Total Orders:", total_orders)

# Calculate total products sold
total_quantity = sales_df["Quantity"].sum()

print("Total Products Sold:", total_quantity)

# Calculate unique customers
total_customers = sales_df["Customer ID"].nunique()

print("Total Customers:", total_customers)
# STEP 8: Monthly Revenue Analysis

# Extract month and year
sales_df["YearMonth"] = sales_df["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = sales_df.groupby("YearMonth")["Sales"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)
import matplotlib.pyplot as plt

# Monthly Revenue Line Chart
plt.figure(figsize=(14, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()
# STEP 9: Top 10 Best-Selling Products

top_products = (
    sales_df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Best-Selling Products:")
print(top_products)
# TOP 10 COUNTRIES BY REVENUE

top_countries = (
    sales_df.groupby("Country")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Revenue:")
print(top_countries)
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 7))

top_countries.sort_values().plot(kind="barh")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Country")

plt.tight_layout()
plt.show()
# TOP 10 CUSTOMERS BY REVENUE

top_customers = (
    sales_df.groupby("Customer ID")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Revenue:")
print(top_customers)
sales_df.to_csv("sales_cleaned.csv", index=False)

print("Cleaned sales data saved successfully!")