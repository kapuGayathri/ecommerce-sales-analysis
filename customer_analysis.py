
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("STEP 1: Loading dataset...")

sales_df = pd.read_csv(
    r"C:\e_commerce_sales\sales_cleaned.csv",
    usecols=[
        "InvoiceDate",
        "Sales",
        "Customer ID",
        "Description",
        "Quantity"
    ],
    low_memory=False
)

sales_df["InvoiceDate"] = pd.to_datetime(sales_df["InvoiceDate"])

print("Dataset loaded successfully!")
print("Dataset Shape:", sales_df.shape)


# ==========================================
# STEP 2: TOP 10 CUSTOMERS BY REVENUE
# ==========================================

print("\nSTEP 2: Top 10 Customers by Revenue")

top_customers = (
    sales_df.dropna(subset=["Customer ID"])
    .groupby("Customer ID")["Sales"]
    .sum()
    .nlargest(10)
)

print(top_customers)


# ==========================================
# STEP 3: YEAR-WISE REVENUE ANALYSIS
# ==========================================

print("\nSTEP 3: Year-wise Revenue Analysis")

sales_df["Year"] = sales_df["InvoiceDate"].dt.year

yearly_revenue = (
    sales_df.groupby("Year")["Sales"]
    .sum()
)

print(yearly_revenue)


# ==========================================
# STEP 4: MONTHLY REVENUE ANALYSIS
# ==========================================

print("\nSTEP 4: Monthly Revenue Analysis")

sales_df["YearMonth"] = sales_df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    sales_df.groupby("YearMonth")["Sales"]
    .sum()
)

print(monthly_revenue)


# ==========================================
# STEP 5: TOP 10 PRODUCTS BY REVENUE
# ==========================================

print("\nSTEP 5: Top 10 Products by Revenue")

top_revenue_products = (
    sales_df.groupby("Description")["Sales"]
    .sum()
    .nlargest(10)
)

print(top_revenue_products)


# ==========================================
# STEP 6: YEAR-WISE REVENUE CHART
# ==========================================

plt.figure(figsize=(8, 5))

yearly_revenue.plot(kind="bar")

plt.title("Year-wise Revenue Analysis")
plt.xlabel("Year")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("yearly_revenue.png", dpi=300)
plt.close()


# ==========================================
# STEP 7: MONTHLY REVENUE CHART
# ==========================================

plt.figure(figsize=(12, 6))

monthly_revenue.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Revenue Trend (2009–2011)")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("monthly_revenue.png", dpi=300)
plt.close()


# ==========================================
# STEP 8: TOP 10 PRODUCTS REVENUE CHART
# ==========================================

plt.figure(figsize=(12, 7))

top_revenue_products.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Product Name")
plt.tight_layout()

plt.savefig("top_10_products_revenue.png", dpi=300)
plt.close()


# ==========================================
# STEP 9: COMPLETION MESSAGE
# ==========================================

print("\n================================")
print("ALL ANALYSES COMPLETED!")
print("================================")

print("\nCharts created successfully:")

print("1. yearly_revenue.png")
print("2. monthly_revenue.png")
print("3. top_10_products_revenue.png")