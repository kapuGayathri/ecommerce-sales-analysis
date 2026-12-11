
import pandas as pd

# STEP 1: Load Dataset

print("STEP 1: Loading dataset...")

sales_df = pd.read_csv(
    r"C:\e_commerce_sales\sales_cleaned.csv",
    low_memory=False
)

sales_df["InvoiceDate"] = pd.to_datetime(sales_df["InvoiceDate"])

print("Dataset loaded successfully!")


# STEP 2: Remove Missing Customer IDs

sales_df = sales_df.dropna(subset=["Customer ID"])


# STEP 3: Set Reference Date

reference_date = sales_df["InvoiceDate"].max() + pd.Timedelta(days=1)


# STEP 4: Calculate RFM Values

rfm = sales_df.groupby("Customer ID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max()).days),
    Frequency=("Invoice", "nunique"),
    Monetary=("Sales", "sum")
).reset_index()


# STEP 5: Display RFM Results

print("\nRFM Analysis Results:")
print(rfm.head(10))


# STEP 6: Create RFM Scores

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)


# STEP 7: Calculate RFM Score

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

print("\nRFM Scores:")
print(rfm.head(10))


# STEP 8: Save Results

rfm.to_csv(
    r"C:\e_commerce_sales\rfm_results.csv",
    index=False
)

print("\nRFM Analysis completed successfully!")
print("Results saved as rfm_results.csv")
