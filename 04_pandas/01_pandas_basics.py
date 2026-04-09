"""
==========================================
MODULE 04: Pandas for Data Engineer
==========================================

Topics:
- DataFrame creation and structure
- Column and row selection
- Data cleaning (nulls, duplicates)
- GroupBy and aggregations
- Merge, Concat, Join
- Date operations
- Export
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# ==========================================
# 1. DATAFRAME CREATION
# ==========================================

# From dictionary
data = {
    "name": ["Ana", "Bruno", "Carlos", "Diana"],
    "age": [25, 30, 35, 28],
    "city": ["SP", "RJ", "SP", "BH"],
    "salary": [5000, 7000, 9000, 6000]
}
df = pd.DataFrame(data)

# From list of dictionaries
records = [
    {"name": "Ana", "age": 25},
    {"name": "Bruno", "age": 30}
]
df = pd.DataFrame(records)

# From CSV
df = pd.read_csv("sales.csv", encoding="utf-8")
df = pd.read_csv("sales.csv", sep=";", decimal=",")
df = pd.read_csv("sales.csv", nrows=100)  # Only first 100 rows

# From JSON
df = pd.read_json("data.json")
df = pd.read_json("data.json", orient="records")

# From Parquet
df = pd.read_parquet("data.parquet")

# From SQL (example with SQLite)
# df = pd.read_sql("SELECT * FROM sales", connection)

# From Excel
df = pd.read_excel("sales.xlsx", sheet_name="Sheet1")

# Basic info
df.shape           # (n_rows, n_columns)
df.columns         # List of columns
df.dtypes          # Types of each column
df.info()          # Detailed information
df.describe()      # Descriptive statistics (numeric)
df.head()          # First 5 rows
df.tail()          # Last 5 rows

# ==========================================
# 2. SELECTION
# ==========================================

# Select COLUMNS
df["name"]                    # Series
df[["name", "age"]]           # DataFrame
df.name                       # Also works

# Select ROWS
df.iloc[0]                    # By index (first row)
df.iloc[-1]                   # Last row
df.iloc[0:5]                  # Slice (rows 0 to 4)

# Select by CONDITION (filter)
df[df["age"] > 30]                         # Age greater than 30
df[(df["age"] > 25) & (df["city"] == "SP")]  # Multiple conditions
df.query("age > 25 and city == 'SP'")       # With query (more readable)

# loc vs iloc
# loc = by label, iloc = by position
df.loc[0, "name"]              # Row 0, column "name"
df.iloc[0, 0]                  # Row 0, column 0
df.loc[0:5, ["name", "age"]]    # Rows 0-5, specific columns

# Filter strings
df[df["name"].str.contains("Ana")]
df[df["city"].isin(["SP", "RJ"])]

# Filter nulls
df[df["age"].isnull()]
df[df["age"].notnull()]

# ==========================================
# 3. DATA CLEANING
# ==========================================

# Null values
df.isnull()                    # Null map (True/False)
df.isnull().sum()              # Null count per column
df.dropna()                    # Remove rows with any null
df.dropna(axis=1)              # Remove columns with any null
df.fillna(0)                   # Fill nulls with 0
df.fillna(df.mean())           # Fill with mean
df["age"].fillna(df["age"].median(), inplace=True)

# Duplicates
df.duplicated()                # Mark duplicates
df.drop_duplicates()            # Remove duplicates
df.drop_duplicates(subset=["name"], keep="last")

# Rename columns
df.rename(columns={"name": "Name", "age": "Age"})
df.columns = ["Name", "Age", "City", "Salary"]

# Change type
df["age"] = df["age"].astype(int)
df["date"] = pd.to_datetime(df["date"])

# Remove columns
df.drop("unused_column", axis=1, inplace=True)
df = df.drop(columns=["column1", "column2"])

# Rename indexes
df.index = ["a", "b", "c", "d"]

# ==========================================
# 4. GROUPBY AND AGGREGATIONS
# ==========================================

# Basic GroupBy
df.groupby("city")["salary"].mean()
df.groupby("city")["salary"].sum()
df.groupby("city")["salary"].count()
df.groupby("city")["salary"].min()
df.groupby("city")["salary"].max()
df.groupby("city")["salary"].agg(["mean", "sum", "count"])

# Multiple aggregations
df.groupby("city").agg({
    "salary": ["mean", "sum"],
    "age": "max"
})

# groupby with transformation
df["percent"] = df.groupby("city")["salary"].transform(
    lambda x: x / x.sum() * 100
)

# Count values
df["city"].value_counts()           # Count
df["city"].value_counts(normalize=True)  # Percentage

# ==========================================
# 5. MERGE, CONCAT, JOIN
# ==========================================

# CONCAT - stack (same columns)
df1 = pd.DataFrame({"name": ["Ana"], "age": [25]})
df2 = pd.DataFrame({"name": ["Bruno"], "age": [30]})
df_total = pd.concat([df1, df2], ignore_index=True)

# MERGE - join (like SQL JOIN)
sales = pd.DataFrame({
    "product_id": [1, 2, 3],
    "sales": [100, 200, 150]
})

products = pd.DataFrame({
    "product_id": [1, 2, 4],
    "name": ["A", "B", "C"]
})

# INNER JOIN (default)
merged = pd.merge(sales, products, on="product_id", how="inner")
# product_id 1 and 2 (intersection)

# LEFT JOIN
merged = pd.merge(sales, products, on="product_id", how="left")
# All from sales + matched from products

# OUTER JOIN
merged = pd.merge(sales, products, on="product_id", how="outer")
# All from both

# ==========================================
# 6. DATE OPERATIONS
# ==========================================

# Convert to datetime
df["date"] = pd.to_datetime(df["date"])
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d")

# Extract components
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.dayofweek
df["quarter"] = df["date"].dt.quarter

# Format
df["date"].dt.strftime("%Y-%m-%d")
df["date"].dt.strftime("%B %d, %Y")

# Operations
df["date"] + timedelta(days=7)
df["date"] - df["date"].min()

# Resampling (for time series)
daily_sales.set_index("date")["amount"].resample("M").sum()

# ==========================================
# 7. PIVOT AND UNPIVOT (Melt)
# ==========================================

# Pivot
df.pivot(index="date", columns="product", values="sales")

# Unpivot (melt)
df_long = df.melt(
    id_vars=["date"],
    value_vars=["product_a", "product_b"],
    var_name="product",
    value_name="sales"
)

# ==========================================
# 8. EXPORT
# ==========================================

# CSV
df.to_csv("output.csv", index=False, sep=",", encoding="utf-8")
df.to_csv("output.csv", index=False, decimal=",")

# Excel
df.to_excel("output.xlsx", sheet_name="Data", index=False)

# JSON
df.to_json("output.json", orient="records", indent=2)

# Parquet
df.to_parquet("output.parquet", compression="snappy")

# SQL
# df.to_sql("table", connection, if_exists="replace", index=False)

# Clipboard
# df.to_clipboard()

# ==========================================
# EXERCISES
# ==========================================

def exercise_1():
    """Load a CSV and return basic statistics"""
    # df = pd.read_csv("sales.csv")
    # Return: mean, sum, min, and max of the "amount" column
    pass

def exercise_2():
    """Filter only sales from January 2024"""
    # df = pd.read_csv("sales.csv")
    # df["date"] = pd.to_datetime(df["date"])
    # Return only records from Jan/2024
    pass

def exercise_3():
    """Calculate total revenue by category"""
    data = {
        "category": ["A", "B", "A", "B", "C"],
        "amount": [100, 200, 150, 300, 250]
    }
    df = pd.DataFrame(data)
    # Return: Series with revenue by category
    return df.groupby("category")["amount"].sum()

def exercise_4():
    """Find the customer with highest spending by city"""
    data = {
        "customer": ["Ana", "Bruno", "Ana", "Carlos"],
        "city": ["SP", "SP", "RJ", "SP"],
        "spending": [1000, 500, 2000, 1500]
    }
    df = pd.DataFrame(data)
    # Return the customer with highest spending in each city
    return df.loc[df.groupby("city")["spending"].idxmax()]


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 04: Pandas")
    print("=" * 50)
    print(f"Exercise 3:\n{exercise_3()}")
    print(f"\nExercise 4:\n{exercise_4()}")
