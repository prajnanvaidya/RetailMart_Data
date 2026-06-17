import pandas as pd
import random

purchase_orders = pd.read_csv(
    "purchase_orders.csv"
)

products = pd.read_csv(
    "products.csv"
)

product_suppliers = pd.read_csv(
    "product_suppliers.csv"
)

purchase_order_items = []

item_id = 1

for _, po in purchase_orders.iterrows():

    supplier_id = po["supplier_id"]

    supplier_products = product_suppliers[
        product_suppliers[
            "supplier_id"
        ] == supplier_id
    ]

    if len(
        supplier_products
    ) == 0:
        continue

    num_products = random.randint(
        2,
        6
    )

    selected = supplier_products.sample(
        n=min(
            num_products,
            len(
                supplier_products
            )
        ),
        replace=False
    )

    for _, row in selected.iterrows():

        product_id = row[
            "product_id"
        ]

        product = products[
            products[
                "product_id"
            ] == product_id
        ].iloc[0]

        quantity = random.randint(
            20,
            300
        )

        unit_cost = round(
            product[
                "unit_cost"
            ],
            2
        )

        purchase_order_items.append({

            "purchase_order_item_id":
                item_id,

            "purchase_order_id":
                int(
                    po[
                        "purchase_order_id"
                    ]
                ),

            "product_id":
                int(
                    product_id
                ),

            "quantity":
                quantity,

            "unit_cost":
                unit_cost
        })

        item_id += 1

purchase_order_items_df = pd.DataFrame(
    purchase_order_items
)

purchase_order_items_df.to_csv(
    "purchase_order_items.csv",
    index=False
)

print(
    "Purchase Order Items:",
    len(
        purchase_order_items_df
    )
)