import pandas as pd

df = pd.read_csv("products.csv")

unknown_count = (
    df["brand"] == "Unknown"
).sum()

print(
    f"Unknown Brands: {unknown_count}"
)