import requests
import pandas as pd
import random
from datetime import datetime, timedelta

NUM_CUSTOMERS = 1000

url = f"https://randomuser.me/api/?results={NUM_CUSTOMERS}&nat=us"

response = requests.get(url)
data = response.json()

customers = []

loyalty_levels = [
    "Bronze",
    "Silver",
    "Gold",
    "Platinum"
]

for idx, user in enumerate(data["results"], start=1):

    customer_name = (
        user["name"]["first"] +
        " " +
        user["name"]["last"]
    )

    reg_date = datetime.fromisoformat(
        user["registered"]["date"].replace("Z", "+00:00")
    )

    last_updated = reg_date + timedelta(
        days=random.randint(0, 365)
    )

    customers.append({
        "customer_id": idx,
        "customer_name": customer_name,
        "email": user["email"],
        "phone": user["phone"],
        "city": user["location"]["city"],
        "state": user["location"]["state"],
        "registration_date":
            reg_date.strftime("%Y-%m-%d"),
        "loyalty_level":
            random.choice(loyalty_levels),
        "last_updated":
            last_updated.strftime("%Y-%m-%d")
    })

df = pd.DataFrame(customers)

df.to_csv(
    "customers.csv",
    index=False
)

print(df.head())
print(f"\nGenerated {len(df)} customers")