# Data Cleaning – E-Commerce Sales Analysis

## 1. Dataset Overview
The original Online Retail II dataset contains 1,067,371 records and 8 columns.

The columns include Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, and Country.

## 2. Data Quality Issues Identified

| Issue | Number of Records |
|---|---:|
| Missing Description | 4,382 |
| Missing Customer ID | 243,007 |
| Duplicate Records | 34,335 |
| Negative Quantity | 22,950 |
| Zero Price | 6,202 |
| Negative Price | 5 |

## 3. Data Cleaning Using Python

The following operations were performed:

- Removed duplicate records.
- Removed records with missing product descriptions.
- Removed records with negative prices.
- Created a new Sales column by multiplying Quantity by Price.
- Retained missing Customer IDs in the general cleaned dataset.

## 4. Sales Analysis Dataset

A separate dataset was prepared for sales analysis using these conditions:

- Quantity greater than zero.
- Price greater than zero.
- Invoice number not starting with "C".

The resulting sales dataset contains 1,007,913 records and 9 columns.

## 5. Important Note

Negative quantities may represent product returns or cancellations. Therefore, they were excluded from the working sales analysis dataset rather than treated as ordinary sales.

Missing Customer IDs were retained in the sales dataset, but customer-level analysis excluded records without a Customer ID.

## 6. Result

The cleaned sales dataset was saved as `sales_cleaned.csv` and used for SQL analysis and Power BI dashboard development.