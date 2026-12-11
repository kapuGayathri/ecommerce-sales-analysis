import pandas as pd
import matplotlib.pyplot as plt

# Load only the required data
file_path = "dataset/online+retail+ii/online_retail_II.xlsx"

df1 = pd.read_excel(file_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(file_path, sheet_name="Year 2010-2011")

df = pd.concat([df1, df2], ignore_index=True)

# Clean the data
df = df.drop_duplicates()
df = df.dropna(subset=["Description"])
df = df[df["Price"] > 0]

# Keep positive sales transactions
sales_df = df[
    (df["Quantity"] > 0) &
    (~df["Invoice"].astype(str).str.startswith("C"))
].copy()

# Calculate top 10 products
top_products = (
    sales_df.groupby("Description")["Quantity"]
    .sum()
    .nlargest(10)
)

# Display bar chart
plt.figure(figsize=(12, 7))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()