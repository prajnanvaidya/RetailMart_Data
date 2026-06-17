import pandas as pd
import random

NUM_PRODUCTS = 500
NUM_SUPPLIERS = 100

mappings = set()

while len(mappings) < 1200:

    product_id = random.randint(
        1,
        NUM_PRODUCTS
    )

    supplier_id = random.randint(
        1,
        NUM_SUPPLIERS
    )

    mappings.add(
        (
            product_id,
            supplier_id
        )
    )

df = pd.DataFrame(
    list(mappings),
    columns=[
        "product_id",
        "supplier_id"
    ]
)

df.to_csv(
    "product_suppliers.csv",
    index=False
)

print(df.head())
print(len(df))