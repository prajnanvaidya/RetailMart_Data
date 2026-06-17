from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker("en_US")

NUM_STORES = 75

regions = {
    "Northeast": [
        "New York",
        "Massachusetts",
        "Pennsylvania"
    ],
    "South": [
        "Texas",
        "Florida",
        "Georgia"
    ],
    "Midwest": [
        "Illinois",
        "Ohio",
        "Michigan"
    ],
    "West": [
        "California",
        "Washington",
        "Oregon"
    ]
}

store_types = [
    "Superstore",
    "Outlet",
    "Express"
]

stores = []

for store_id in range(1, NUM_STORES + 1):

    region = random.choice(
        list(regions.keys())
    )

    state = random.choice(
        regions[region]
    )

    stores.append({
        "store_id": store_id,
        "store_name":
            f"RetailMart Store {store_id}",
        "city": fake.city(),
        "state": state,
        "region": region,
        "manager_name":
            fake.name(),
        "store_type":
            random.choice(store_types),
        "last_updated":
            (
                datetime.today()
                -
                timedelta(
                    days=random.randint(0,365)
                )
            ).strftime("%Y-%m-%d")
    })

df = pd.DataFrame(stores)

df.to_csv(
    "stores.csv",
    index=False
)

print(df.head())
print(f"Generated {len(df)} stores")