# validate_products.py

import pandas as pd

df = pd.read_csv("products.csv")

print("=" * 60)
print("ROW COUNT")
print("=" * 60)
print(len(df))

print("\n" + "=" * 60)
print("CATEGORY DISTRIBUTION")
print("=" * 60)
print(df["category"].value_counts())

print("\n" + "=" * 60)
print("SUBCATEGORY DISTRIBUTION")
print("=" * 60)
print(df["subcategory"].value_counts())

print("\n" + "=" * 60)
print("BRAND DISTRIBUTION")
print("=" * 60)
print(df["brand"].value_counts().head(50))

print("\n" + "=" * 60)
print("UNKNOWN BRANDS")
print("=" * 60)
print((df["brand"] == "Unknown").sum())

print("\n" + "=" * 60)
print("UNIT COST >= UNIT PRICE")
print("=" * 60)

invalid_cost = df[
    df["unit_cost"] >= df["unit_price"]
]

print(len(invalid_cost))

if len(invalid_cost) > 0:
    print(invalid_cost.head())

print("\n" + "=" * 60)
print("INVALID RATINGS")
print("=" * 60)

invalid_rating = df[
    (df["product_rating"] < 0)
    |
    (df["product_rating"] > 5)
]

print(len(invalid_rating))

if len(invalid_rating) > 0:
    print(invalid_rating.head())

print("\n" + "=" * 60)
print("DUPLICATE SKU")
print("=" * 60)

duplicate_sku = (
    df["sku"]
    .duplicated()
    .sum()
)

print(duplicate_sku)

print("\n" + "=" * 60)
print("NULL VALUES")
print("=" * 60)

print(df.isnull().sum())

print("\n" + "=" * 60)
print("SAMPLE PRODUCTS")
print("=" * 60)

print(
    df[
        [
            "product_name",
            "category",
            "brand",
            "unit_cost",
            "unit_price",
            "product_rating"
        ]
    ]
    .head(20)
)