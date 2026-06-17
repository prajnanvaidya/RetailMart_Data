import pandas as pd

print(
    len(
        pd.read_csv(
            "inventory.csv"
        )
    )
)

print(
    len(
        pd.read_csv(
            "purchase_orders.csv"
        )
    )
)

print(
    len(
        pd.read_csv(
            "purchase_order_items.csv"
        )
    )
)