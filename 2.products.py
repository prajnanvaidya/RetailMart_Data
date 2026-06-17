import requests
import pandas as pd
import random

# -----------------------------
# Fetch Products from DummyJSON
# -----------------------------

url = "https://dummyjson.com/products?limit=0"

data = requests.get(url).json()

base_products = data["products"]

# -----------------------------
# Category Mapping
# -----------------------------

category_mapping = {

    "smartphones": "Electronics",
    "laptops": "Electronics",
    "tablets": "Electronics",
    "mobile-accessories": "Electronics",

    "mens-shirts": "Fashion",
    "mens-shoes": "Fashion",
    "mens-watches": "Fashion",
    "womens-dresses": "Fashion",
    "womens-bags": "Fashion",
    "womens-shoes": "Fashion",
    "womens-watches": "Fashion",
    "womens-jewellery": "Fashion",
    "tops": "Fashion",
    "sunglasses": "Fashion",

    "furniture": "Home & Living",
    "home-decoration": "Home & Living",
    "kitchen-accessories": "Home & Living",

    "groceries": "Groceries",

    "beauty": "Beauty",
    "skin-care": "Beauty",
    "fragrances": "Beauty",

    "vehicle": "Automotive",
    "motorcycle": "Automotive",

    "sports-accessories": "Sports"
}

# -----------------------------
# Brand Mapping
# -----------------------------

brand_mapping = {

    "groceries": [
        "Nestle",
        "Kellogg",
        "PepsiCo",
        "Unilever",
        "General Mills"
    ],

    "kitchen-accessories": [
        "KitchenAid",
        "Prestige",
        "Hamilton",
        "Cuisinart",
        "Tefal"
    ],

    "sports-accessories": [
        "Nike",
        "Adidas",
        "Puma",
        "Under Armour"
    ],

    "mobile-accessories": [
        "Belkin",
        "Anker",
        "Spigen",
        "OtterBox"
    ],

    "home-decoration": [
        "IKEA",
        "Urban Decor",
        "HomeStyle",
        "DecoLiving"
    ],

    "tablets": [
        "Apple",
        "Samsung",
        "Lenovo"
    ],

    "smartphones": [
        "Apple",
        "Samsung",
        "Google",
        "OnePlus",
        "Xiaomi"
    ],

    "laptops": [
        "Dell",
        "HP",
        "Lenovo",
        "Apple",
        "Asus"
    ],

    "beauty": [
        "Loreal",
        "Maybelline",
        "Nivea",
        "Dove"
    ],

    "fragrances": [
        "Chanel",
        "Dior",
        "Gucci",
        "Versace"
    ],

    "furniture": [
        "IKEA",
        "Ashley",
        "Knoll",
        "Herman Miller"
    ],

    "mens-shirts": [
        "Nike",
        "Levis",
        "Adidas",
        "Polo"
    ],

    "mens-shoes": [
        "Nike",
        "Adidas",
        "Puma",
        "Reebok"
    ],

    "mens-watches": [
        "Rolex",
        "Casio",
        "Seiko",
        "Fossil"
    ],

    "womens-bags": [
        "Coach",
        "Michael Kors",
        "Kate Spade",
        "Guess"
    ],

    "womens-dresses": [
        "Zara",
        "H&M",
        "Calvin Klein",
        "Tommy Hilfiger"
    ],

    "womens-jewellery": [
        "Pandora",
        "Tiffany",
        "Swarovski"
    ],

    "womens-shoes": [
        "Nike",
        "Adidas",
        "Puma",
        "Steve Madden"
    ],

    "womens-watches": [
        "Rolex",
        "Fossil",
        "Casio",
        "Michael Kors"
    ],

    "skin-care": [
        "Nivea",
        "Cetaphil",
        "Loreal",
        "Neutrogena"
    ],

    "vehicle": [
        "Toyota",
        "Ford",
        "Honda",
        "Chevrolet"
    ],

    "motorcycle": [
        "Yamaha",
        "Honda",
        "Kawasaki",
        "Suzuki"
    ],

    "sunglasses": [
        "RayBan",
        "Oakley",
        "Prada",
        "Gucci"
    ],

    "tops": [
        "Nike",
        "Adidas",
        "Zara",
        "H&M"
    ]
}

# -----------------------------
# Product Variants
# -----------------------------

suffixes = [
    "Standard",
    "Plus",
    "Pro",
    "Premium",
    "XL"
]

products = []

product_id = 1

while len(products) < 500:

    for p in base_products:

        if len(products) >= 500:
            break

        subcategory = p["category"]

        category = category_mapping.get(
            subcategory,
            "Other"
        )

        # Brand Assignment

        if p.get("brand") and str(p["brand"]).strip():

            brand = p["brand"]

        else:

            if subcategory in brand_mapping:

                brand = random.choice(
                    brand_mapping[subcategory]
                )

            else:

                brand = "Generic"

        variant = random.choice(
            suffixes
        )

        product_name = (
            f"{p['title']} {variant}"
        )

        unit_price = round(
            float(p["price"]),
            2
        )

        unit_cost = round(
            unit_price *
            random.uniform(
                0.55,
                0.75
            ),
            2
        )

        rating = round(
            float(
                p.get(
                    "rating",
                    random.uniform(
                        2.0,
                        5.0
                    )
                )
            ),
            2
        )

        products.append({

            "product_id":
                product_id,

            "product_name":
                product_name,

            "category":
                category,

            "subcategory":
                subcategory,

            "brand":
                brand,

            "sku":
                f"SKU-{product_id:05d}",

            "unit_cost":
                unit_cost,

            "unit_price":
                unit_price,

            "product_rating":
                rating,

            "last_updated":
                p["meta"]["updatedAt"][:10]
        })

        product_id += 1

# -----------------------------
# Save CSV
# -----------------------------

df = pd.DataFrame(products)

df.to_csv(
    "products.csv",
    index=False
)

print(df.head())

print(
    f"\nGenerated {len(df)} products"
)

print(
    "\nUnknown Brands:",
    (df["brand"] == "Unknown").sum()
)