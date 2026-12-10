"""
Calculate available quantity: onHand - reserved.
Build a dictionary using (itemId, shipNode) as a tuple key.
Find items with positive available inventory in 9004 but zero or missing inventory in 9005.
Calculate total available quantity per ship node.
Find items with available quantity below 50.
"""

from itertools import groupby

inventory = [
    {"itemId": "1788249", "shipNode": "9004", "onHand": 100, "reserved": 20},
    {"itemId": "1788249", "shipNode": "9005", "onHand": 50, "reserved": 10},
    {"itemId": "2701019", "shipNode": "9004", "onHand": 200, "reserved": 50},
    {"itemId": "2701019", "shipNode": "9005", "onHand": 0, "reserved": 0},
    {"itemId": "3502011", "shipNode": "9004", "onHand": 80, "reserved": 10},
    {"itemId": "4503012", "shipNode": "9005", "onHand": 150, "reserved": 20},
    {"itemId": "5504013", "shipNode": "9004", "onHand": 0, "reserved": 0},
]

# Function to get available quantity Dictionary key as Tuple (item ID, Ship Node)
inventory_dict = {
    (inv.get("itemId"), inv.get("shipNode")): inv.get("onHand", 0)
    - inv.get("reserved", 0)
    for inv in inventory
}

print("Inventory Dictionary: ", inventory_dict)

inventory_below_50 = [
    item["itemId"] for item in inventory if item["onHand"] - item["reserved"] < 50
]
print("Items with inventory less than 50: ", inventory_below_50)


# Finding item with quantity below 50 alternative way as I already figured out the availability
inventory_below_50 = [key[0] for key, value in inventory_dict.items() if value < 50]
print("Items with inventory less than 50: ", inventory_below_50)

# Calculate total available quantity per ship node. approach should be to use groupby
# to get the data definately I need to sort it first

# Sorting based on ShipNode key
sorter_inv_list = sorted(inventory, key=lambda inv: inv["shipNode"])
print("Sorted list: ", sorter_inv_list)

for shipnode, group in groupby(sorter_inv_list, lambda inv: inv.get("shipNode")):
    print("Ship Node: ", shipnode)
    print("Sum of inventory: ", sum((gro["onHand"] for gro in group), 0))

shipnode_inv_dir = {
    shipnode: sum((gro["onHand"] for gro in group), 0)
    for shipnode, group in groupby(sorter_inv_list, lambda inv: inv.get("shipNode"))
}

print(shipnode_inv_dir)

# Find items with positive available inventory in 9004 but zero or missing inventory in 9005.
item__with_9004_inv = [
    item["itemId"]
    for item in inventory
    if (item["shipNode"] == "9004" and item["onHand"] > 0)
]
print(item__with_9004_inv)

for item in item__with_9004_inv:
    item_tuple = (item, "9005")
    if inventory_dict.get(item_tuple) == None or inventory_dict.get(item_tuple) == 0:
        print(item)
