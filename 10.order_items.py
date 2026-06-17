import pandas as pd
import random

orders = pd.read_csv(
    "orders.csv"
)

products = pd.read_csv(
    "products.csv"
)

order_items = []

order_item_id = 1

for _, order in orders.iterrows():

    num_items = random.randint(
        1,
        4
    )

    selected_products = products.sample(
        n=num_items,
        replace=False
    )

    for _, product in selected_products.iterrows():

        quantity = random.randint(
            1,
            5
        )

        item_amount = round(
            quantity *
            product["unit_price"],
            2
        )

        order_items.append({

            "order_item_id":
                order_item_id,

            "order_id":
                int(
                    order["order_id"]
                ),

            "product_id":
                int(
                    product["product_id"]
                ),

            "quantity":
                quantity,

            "item_amount":
                item_amount
        })

        order_item_id += 1

order_items_df = pd.DataFrame(
    order_items
)

order_items_df.to_csv(
    "order_items.csv",
    index=False
)

print(
    "Order Items Generated:",
    len(order_items_df)
)