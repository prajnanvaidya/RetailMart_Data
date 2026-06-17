import pandas as pd
import random
from faker import Faker

fake = Faker("en_US")

customers = pd.read_csv("customers.csv")
stores = pd.read_csv("stores.csv")

NUM_ORDERS = 25000

sales_channels = [
    "In-Store",
    "Ecommerce"
]

payment_methods = [
    "Credit Card",
    "Debit Card",
    "Cash",
    "UPI"
]

order_statuses = [
    "Completed",
    "Completed",
    "Completed",
    "Pending",
    "Cancelled"
]

orders = []

for order_id in range(1, NUM_ORDERS + 1):

    orders.append({

        "order_id":
            order_id,

        "customer_id":
            random.randint(
                1,
                len(customers)
            ),

        "store_id":
            random.randint(
                1,
                len(stores)
            ),

        "order_date":
            fake.date_between(
                start_date="-2y",
                end_date="today"
            ),

        "sales_channel":
            random.choice(
                sales_channels
            ),

        "payment_method":
            random.choice(
                payment_methods
            ),

        "order_status":
            random.choice(
                order_statuses
            ),

        "total_amount":
            0
    })

orders_df = pd.DataFrame(
    orders
)

orders_df.to_csv(
    "orders.csv",
    index=False
)

print(
    "Orders Generated:",
    len(orders_df)
)