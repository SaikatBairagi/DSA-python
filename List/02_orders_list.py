"""
Filter all orders belonging to enterprise VSI.
Find all orders with status Created.
Group orders by status into a dictionary.
Calculate total order amount for each enterprise.
Find the order with the highest amount without using max().
"""

from functools import reduce
from itertools import groupby

orders = [
    {"orderNo": "Y1001", "enterprise": "VSI", "status": "Created", "amount": 150.00},
    {"orderNo": "Y1002", "enterprise": "VSI", "status": "Shipped", "amount": 250.00},
    {"orderNo": "Y1003", "enterprise": "VSI", "status": "Created", "amount": 100.00},
    {"orderNo": "Y1004", "enterprise": "ABC", "status": "Cancelled", "amount": 300.00},
    {"orderNo": "Y1005", "enterprise": "ABC", "status": "Shipped", "amount": 450.00},
    {"orderNo": "Y1006", "enterprise": "VSI", "status": "Shipped", "amount": 200.00},
]

vs_orders = [order for order in orders if order.get("enterprise") == "VSI"]
print(vs_orders)

vs_orders = [
    order.get("orderNo") for order in orders if order.get("status") == "Created"
]
print(vs_orders)

# Apply Reduce to get the total amount for all orders
total_amount = reduce(lambda total, order: total + order.get("amount", 0), orders, 0)
print("total_amount: ", total_amount)

highest_amount = reduce(lambda total, order: total + order.get("amount", 0), orders, 0)
print("total_amount: ", total_amount)

# Highest amount order in a list with sorted approach
sorted_orders = sorted(orders, key=lambda order: order.get("amount", 0), reverse=True)
print("Max Order value: ", sorted_orders[0])

# Highest amount order in a list with max approach
max_value_order = max(orders, key=lambda order: order["amount"])
print("Order with max value: ", sorted_orders[0])

# Find the highest-value order belonging to enterprise VSI with status Shipped
# Chaining filter with max
highest_vsi_order_value = max(
    filter(lambda order: order["enterprise"] == "VSI", orders),
    key=lambda vs_order: vs_order["amount"],
)
print("highest_vsi_order_value: ", highest_vsi_order_value)

# grouping by the Enterprise Key
sorted_order = sorted(orders, key=lambda order: order.get("enterprise"))
grouped_orders = {}
for enterprise, group in groupby(sorted_order, key=lambda order: order["enterprise"]):
    # print("enterprise:", enterprise)
    # print("group:", list(group))
    grouped_orders[enterprise] = list(group)

# Adding the amount by enterprise
# print(grouped_orders)

for enterprise in grouped_orders.keys():
    list_orders = grouped_orders.get(enterprise, [])
    total_amount_by_ent = sum(
        (map(lambda order: order.get("amount", 0), list_orders)), start=0
    )
    print("Enterprise: ", enterprise, "Total by Ent: ", total_amount_by_ent)
