# Name: Abhijeet | Roll No: 10040 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rows = [
    (1, "2025-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (2, "2025-01-07", "South", "Electronics", "Phone", 5, 20000),
    (3, "2025-01-09", "East", "Furniture", "Chair", 10, 2500),
    (4, "2025-01-12", "West", "Furniture", "Desk", 4, 8000),
    (5, "2025-01-15", "North", "Clothing", "Jacket", 8, 3000),
    (6, "2025-01-18", "South", "Clothing", "Jeans", np.nan, 1800),
    (7, "2025-01-20", "East", "Electronics", "Tablet", 6, np.nan),
    (8, "2025-01-22", "West", None, "Headphones", 12, 1500),
    (9, "2025-01-25", None, "Furniture", "Sofa", 2, 30000),
    (10, "2025-01-28", "North", "Electronics", "Monitor", 7, 12000),
    (11, "2025-02-02", "South", "Furniture", "Shelf", 9, 3500),
    (12, "2025-02-05", "East", "Clothing", "Shirt", 15, 1200),
    (13, "2025-02-09", "West", "Electronics", "Camera", 2, 45000),
    (14, "2025-02-12", "North", "Clothing", "Shoes", 11, 2800),
    (15, "2025-02-15", "South", "Electronics", "Phone", 4, 20000),
    (3, "2025-01-09", "East", "Furniture", "Chair", 10, 2500),     # duplicate
    (10, "2025-01-28", "North", "Electronics", "Monitor", 7, 12000),  # duplicate
]
cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(rows, columns=cols)
print("Missing values:\n", df.isna().sum(), "\nDuplicates:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for c in ["Region", "Category"]:
    df[c] = df[c].fillna(df[c].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]       # aligned Series arithmetic
print("\nCleaned data:\n", df)

print("\nloc  (North region, selected cols):\n",
      df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\niloc (first 3 rows, first 4 cols):\n", df.iloc[:3, :4])

print("\nSales by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())
df.to_csv("cleaned_sales.csv", index=False)
