
import pandas as pd

# 16 original sales records + 2 duplicate records = 18 rows
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 116,
                 117, 118],
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04",
        "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08",
        "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15", "2026-01-16",
        "2026-01-03", "2026-01-07"
    ],
    "Region": [
        "North", "South", "East", "West", "North", None,
        "East", "West", "South", "North", "East", "West",
        "South", "North", "East", "West", "East", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Furniture", "Electronics"
    ],
    "Product": [
        "Laptop", "Shirt", "Chair", "Mobile", "Jeans", "Table",
        "Headphones", "Shoes", "Sofa", "Tablet", "Jacket",
        "Desk", "Mobile", "Shirt", "Chair", "Laptop",
        "Chair", "Headphones"
    ],
    "Units_Sold": [
        2, 5, 3, 4, 6, 2, None, 5, 1, 3, 4, 2, 5, 7, 2, 1,
        3, 4
    ],
    "Unit_Price": [
        50000, 800, 4000, 15000, 1200, 7000, 1500, None,
        25000, 30000, 2500, 9000, 15000, 800, 4000, 50000,
        4000, 1500
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df.loc[16] = df.loc[2]
df.loc[17] = df.loc[6]

print("ORIGINAL DATA")
print(df)

# Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicate rows
df = df.drop_duplicates()

print("\nDATA AFTER REMOVING DUPLICATES")
print(df)

# Check missing values
print("\nMISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# Fill numerical missing values using median
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Fill categorical missing values using mode
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Fill missing dates using date mode
df["Date"] = df["Date"].fillna(df["Date"].mode()[0])

# Calculate Total_Sales using Series arithmetic and index alignment
units_series = df["Units_Sold"]
price_series = df["Unit_Price"]

df["Total_Sales"] = units_series * price_series

print("\nCLEANED SALES DATA")
print(df)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# Select data using loc
print("\nLOC: NORTH REGION RECORDS")
print(df.loc[df["Region"] == "North",
             ["Order_ID", "Product", "Total_Sales"]])

# Select data using iloc
print("\nILOC: FIRST FIVE ROWS")
print(df.iloc[0:5])

# Group summary by Region
print("\nREGION-WISE SALES SUMMARY")
region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)
print(region_summary)

# Group summary by Category
print("\nCATEGORY-WISE SALES SUMMARY")
category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)
print(category_summary)

# Descriptive statistics
print("\nDESCRIPTIVE STATISTICS")
print(df.describe())

# Save cleaned data automatically
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned data saved as cleaned_sales_data.csv")
