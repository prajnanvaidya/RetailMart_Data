import pandas as pd

orders = pd.read_csv(
    "orders.csv"
)

order_items = pd.read_csv(
    "order_items.csv"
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

    "total_amount"

]

orders = orders.drop(
    columns=["total_amount"]
)

orders = orders.merge(

    totals,

    on="order_id",

    how="left"

)

orders["total_amount"] = (

    orders["total_amount"]

    .fillna(0)

)

orders.to_csv(

    "orders.csv",

    index=False
)

print(
    "Orders Updated Successfully"
)