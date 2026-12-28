import pandas as pd

df = pd.read_csv("dataset/Sample - Superstore.csv", encoding="latin1")

print(df.head())

print("Shape:", df.shape)
print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:", df.duplicated().sum())
print("Data Types:")
print(df.dtypes)

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print(df[["Order Date", "Ship Date"]].dtypes)

print("\n--- BUSINESS KPIs ---")

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Quantity Sold:", df["Quantity"].sum())
print("Total Orders:", df["Order ID"].nunique())

print("\n--- CATEGORY-WISE SALES ---")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)

print("\n--- CATEGORY-WISE PROFIT ---")

category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit)

print("\n--- REGION-WISE SALES ---")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

print("\n--- REGION-WISE PROFIT ---")

region_profit = df.groupby("Region")["Profit"].sum()

print(region_profit)

print("\n--- SEGMENT-WISE SALES ---")

segment_sales = df.groupby("Segment")["Sales"].sum()

print(segment_sales)

print("\n--- SEGMENT-WISE PROFIT ---")

segment_profit = df.groupby("Segment")["Profit"].sum()

print(segment_profit)

print("\n--- SUB-CATEGORY-WISE SALES ---")

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

print("Total Sub-Categories:", df["Sub-Category"].nunique())
print(subcategory_sales.sort_values(ascending=False).to_string())

print("\n--- TOP 10 PRODUCTS BY SALES ---")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products.to_string())

print("\n--- YEAR-WISE SALES ---")

yearly_sales = df.groupby(df["Order Date"].dt.year)["Sales"].sum()

print(yearly_sales)

print("\n--- MONTHLY SALES ---")

monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print(monthly_sales)

print("\n--- DISCOUNT VS PROFIT ---")

discount_profit = df.groupby("Discount")["Profit"].mean()

print(discount_profit.to_string())

print("\n--- SUB-CATEGORY-WISE PROFIT ---")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

print(subcategory_profit.sort_values().to_string())

import matplotlib.pyplot as plt
import os
os.makedirs("reports", exist_ok=True)

plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("reports/category_sales.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))

category_profit.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("reports/category_profit.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))

yearly_sales.plot(kind="line", marker="o")

plt.title("Year-wise Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")

plt.grid(True)
plt.tight_layout()
plt.savefig("reports/yearly_sales.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("reports/region_sales.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(10, 6))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.tight_layout()
plt.savefig("reports/top_10_products.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(9, 5))

discount_profit.plot(kind="bar")

plt.title("Discount vs Average Profit")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.xticks(rotation=45)

plt.axhline(y=0, linestyle="--")
plt.tight_layout()
plt.savefig("reports/discount_vs_profit.png", dpi=300, bbox_inches="tight")
plt.show()
print("Final Shape:", df.shape)
