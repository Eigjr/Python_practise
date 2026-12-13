""" 
import json

with open("orders.json", "r") as f:
    data = json.load(f)

rows = []

for order in data["orders"]:
    for item in order["items"]:
        rows.append({
            "order_id":order["id"],
            "sku": item["sku"],
            "qty": item["qty"]
        })

print(rows)


#while loop 
# for loops
"""

yes = 10

for i in range(1, yes+1):
    print(i)


count = 0
while count <= 100000000000:
    print(f"count is {count}")
    count += 1