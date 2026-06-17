import pandas as pd
import random
from datetime import datetime, timedelta

products = pd.read_csv("products.csv")
stores = pd.read_csv("stores.csv")

inventory = []

inventory_id = 1

for _, product in products.iterrows():

    selected_stores = stores.sample(
        n=random.randint(10, 30),
        replace=False
    )

    for _, store in selected_stores.iterrows():

        safety_stock = random.randint(
            10,
            50
        )

        reorder_level = random.randint(
            safety_stock + 10,
            safety_stock + 100
        )

        stock_quantity = random.randint(
            0,
            500
        )

        inventory.append({

            "inventory_id":
                inventory_id,

            "product_id":
                int(product["product_id"]),

            "store_id":
                int(store["store_id"]),

            "stock_quantity":
                stock_quantity,

            "reorder_level":
                reorder_level,

            "safety_stock":
                safety_stock,

            "last_updated":
                (
                    datetime.today()
                    -
                    timedelta(
                        days=random.randint(
                            0,
                            365
                        )
                    )
                ).strftime("%Y-%m-%d")
        })

        inventory_id += 1

inventory_df = pd.DataFrame(
    inventory
)

inventory_df.to_csv(
    "inventory.csv",
    index=False
)

print(
    "Inventory Records:",
    len(inventory_df)
)