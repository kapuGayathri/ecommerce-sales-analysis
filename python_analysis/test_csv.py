import pandas as pd
import time

print("Starting CSV loading...")

start = time.time()

df = pd.read_csv(
    r"C:\e_commerce_sales\sales_cleaned.csv",
    usecols=["InvoiceDate", "Sales", "Customer ID", "Description", "Quantity"]
)

print("CSV loaded successfully!")
print("Dataset shape:", df.shape)
print("Time taken:", round(time.time() - start, 2), "seconds")