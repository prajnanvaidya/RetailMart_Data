from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker("en_US")

NUM_SUPPLIERS = 100

suppliers = []

for supplier_id in range(
    1,
    NUM_SUPPLIERS + 1
):

    suppliers.append({
        "supplier_id":
            supplier_id,

        "supplier_name":
            fake.company(),

        "contact_person":
            fake.name(),

        "phone":
            fake.phone_number(),

        "email":
            fake.company_email(),

        "city":
            fake.city(),

        "country":
            "USA",

        "supplier_rating":
            round(
                random.uniform(3.0,5.0),
                1
            ),

        "last_updated":
            (
                datetime.today()
                -
                timedelta(
                    days=random.randint(0,365)
                )
            ).strftime("%Y-%m-%d")
    })

df = pd.DataFrame(suppliers)

df.to_csv(
    "suppliers.csv",
    index=False
)

print(df.head())
print(
    f"Generated {len(df)} suppliers"
)