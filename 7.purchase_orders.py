import pandas as pd
import random
from datetime import datetime, timedelta

suppliers = pd.read_csv(
    "suppliers.csv"
)

NUM_PO = 4000

statuses = [
    "Created",
    "Approved",
    "Delivered",
    "Cancelled"
]

purchase_orders = []

for po_id in range(
    1,
    NUM_PO + 1
):

    order_date = (
        datetime.today()
        -
        timedelta(
            days=random.randint(
                0,
                730
            )
        )
    )

    expected_delivery = (
        order_date
        +
        timedelta(
            days=random.randint(
                3,
                30
            )
        )
    )

    purchase_orders.append({

        "purchase_order_id":
            po_id,

        "supplier_id":
            random.randint(
                1,
                len(suppliers)
            ),

        "purchase_order_date":
            order_date.strftime(
                "%Y-%m-%d"
            ),

        "expected_delivery_date":
            expected_delivery.strftime(
                "%Y-%m-%d"
            ),

        "status":
            random.choice(
                statuses
            )
    })

purchase_orders_df = pd.DataFrame(
    purchase_orders
)

purchase_orders_df.to_csv(
    "purchase_orders.csv",
    index=False
)

print(
    "Purchase Orders:",
    len(
        purchase_orders_df
    )
)