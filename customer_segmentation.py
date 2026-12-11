
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load Dataset

print("STEP 1: Loading dataset...")

sales_df = pd.read_csv(
    r"C:\e_commerce_sales\sales_cleaned.csv",
    usecols=["Customer ID", "Sales"],
    low_memory=False
)

print("Dataset loaded successfully!")


# STEP 2: Remove Missing Customer IDs

sales_df = sales_df.dropna(subset=["Customer ID"])


# STEP 3: Calculate Total Revenue per Customer

customer_revenue = (
    sales_df.groupby("Customer ID")["Sales"]
    .sum()
    .reset_index()
)

customer_revenue.rename(
    columns={"Sales": "TotalRevenue"},
    inplace=True
)

print("\nTotal Revenue per Customer:")
print(customer_revenue.head())


# STEP 4: Divide Customers into Three Segments

customer_revenue["Segment"] = pd.qcut(
    customer_revenue["TotalRevenue"].rank(method="first"),
    q=3,
    labels=["Low Value", "Medium Value", "High Value"]
)

print("\nCustomer Segmentation:")
print(customer_revenue.head(10))


# STEP 5: Analyze Each Customer Segment

segment_analysis = (
    customer_revenue.groupby("Segment", observed=False)
    .agg(
        Total_Customers=("Customer ID", "count"),
        Total_Revenue=("TotalRevenue", "sum")
    )
)

print("\nCustomer Segment Analysis:")
print(segment_analysis)


# STEP 6: Create Customer Segmentation Chart

segment_analysis["Total_Customers"].plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Customer Segmentation Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("customer_segmentation.png", dpi=300)
plt.close()


# STEP 7: Save Segmentation Results

customer_revenue.to_csv(
    r"C:\e_commerce_sales\customer_segments.csv",
    index=False
)

print("\nCustomer segmentation completed successfully!")
print("Chart saved: customer_segmentation.png")
print("Dataset saved: customer_segments.csv")
