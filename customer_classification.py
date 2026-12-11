
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load RFM Dataset

print("STEP 1: Loading RFM dataset...")

rfm = pd.read_csv(
    r"C:\e_commerce_sales\rfm_results.csv"
)

print("Dataset loaded successfully!")


# STEP 2: Define Customer Categories

def classify_customer(row):

    r = row["R_Score"]
    f = row["F_Score"]
    m = row["M_Score"]

    if r >= 3 and f >= 3 and m >= 3:
        return "Best Customers"

    elif f >= 3 and r >= 2:
        return "Loyal Customers"

    elif r >= 3 and f == 2:
        return "Potential Loyalists"

    elif r == 4 and f == 1:
        return "New Customers"

    elif r <= 2 and (f >= 3 or m >= 3):
        return "At Risk Customers"

    elif r <= 2 and f <= 2 and m <= 2:
        return "Lost Customers"

    else:
        return "Regular Customers"


# STEP 3: Apply Customer Classification

rfm["Customer_Category"] = rfm.apply(
    classify_customer,
    axis=1
)

print("\nCustomer Classification Results:")
print(rfm.head(10))


# STEP 4: Count Customers in Each Category

category_count = (
    rfm["Customer_Category"]
    .value_counts()
)

print("\nCustomer Category Count:")
print(category_count)


# STEP 5: Calculate Revenue by Category

category_revenue = (
    rfm.groupby("Customer_Category")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Customer Category:")
print(category_revenue)


# STEP 6: Create Customer Category Chart

plt.figure(figsize=(10, 6))

category_count.plot(kind="bar")

plt.title("Customer Classification Analysis")
plt.xlabel("Customer Category")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig(
    r"C:\e_commerce_sales\customer_classification.png",
    dpi=300
)

plt.close()


# STEP 7: Save Final Results

rfm.to_csv(
    r"C:\e_commerce_sales\customer_classification.csv",
    index=False
)

print("\nCustomer Classification Completed Successfully!")
print("Chart saved: customer_classification.png")
print("Dataset saved: customer_classification.csv")
