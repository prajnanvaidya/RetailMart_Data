import pandas as pd

orders = pd.read_csv(
    "orders.csv"
)

order_items = pd.read_csv(
    "order_items.csv"
)

print(
    "Orders:",
    len(orders)
)

print(
    "Order Items:",
    len(order_items)
)

orders_with_items = set(
    order_items["order_id"]
)

orders_without_items = len(

    orders[
        ~orders["order_id"].isin(
            orders_with_items
        )
    ]

)

print(
    "Orders without items:",
    orders_without_items
)

totals = (

    order_items

    .groupby("order_id")

    ["item_amount"]

    .sum()

    .reset_index()

)

totals.columns = [
    "order_id",
    "calculated_total"
]

merged = orders.merge(
    totals,
    on="order_id"
)

difference = (

    merged["total_amount"]

    - merged["calculated_total"]

).abs().max()

print(
    "Max Difference:",
    difference
)