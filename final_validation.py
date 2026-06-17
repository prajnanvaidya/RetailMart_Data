import pandas as pd

customers = pd.read_csv("customers.csv")
products = pd.read_csv("products.csv")
stores = pd.read_csv("stores.csv")
suppliers = pd.read_csv("suppliers.csv")

orders = pd.read_csv("orders.csv")
order_items = pd.read_csv("order_items.csv")

inventory = pd.read_csv("inventory.csv")

purchase_orders = pd.read_csv("purchase_orders.csv")
purchase_order_items = pd.read_csv("purchase_order_items.csv")

product_suppliers = pd.read_csv("product_suppliers.csv")

print("Invalid Customer FK:",
      len(
          orders[
              ~orders["customer_id"].isin(
                  customers["customer_id"]
              )
          ]
      )
)

print("Invalid Store FK:",
      len(
          orders[
              ~orders["store_id"].isin(
                  stores["store_id"]
              )
          ]
      )
)

print("Invalid Product FK in Order Items:",
      len(
          order_items[
              ~order_items["product_id"].isin(
                  products["product_id"]
              )
          ]
      )
)

print("Invalid Order FK:",
      len(
          order_items[
              ~order_items["order_id"].isin(
                  orders["order_id"]
              )
          ]
      )
)

print("Invalid Inventory Product FK:",
      len(
          inventory[
              ~inventory["product_id"].isin(
                  products["product_id"]
              )
          ]
      )
)

print("Invalid Inventory Store FK:",
      len(
          inventory[
              ~inventory["store_id"].isin(
                  stores["store_id"]
              )
          ]
      )
)

print("Invalid Supplier FK:",
      len(
          purchase_orders[
              ~purchase_orders["supplier_id"].isin(
                  suppliers["supplier_id"]
              )
          ]
      )
)

print("Invalid Purchase Order FK:",
      len(
          purchase_order_items[
              ~purchase_order_items["purchase_order_id"].isin(
                  purchase_orders["purchase_order_id"]
              )
          ]
      )
)

print("Invalid Product FK in Procurement:",
      len(
          purchase_order_items[
              ~purchase_order_items["product_id"].isin(
                  products["product_id"]
              )
          ]
      )
)