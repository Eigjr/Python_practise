import json

data = {
    "orders":[
        {"id":1, "items":[{"sku":"A1", "qty": 2}]},
        {"id":2, "items":[{"sku":"B2", "qty": 1}]},
        {"id":3, "items":[{"sku":"C3", "qty": 5}]},
        {"id":4, "items":[{"sku":"D4", "qty":18}]}

    ]
}

data_2 = {
    "orders":[
        {"id":1, "items":[{"sku":"A1", "qty": 2}]},
        {"id":2, "items":[{"sku":"B2", "qty": 1}]},
        {"id":3, "items":[{"sku":"C3", "qty": 5}]},
        {"id":4, "items":[{"sku":"D4", "qty":18}]}

    ]
}


with open ("orders.json", "w") as f:
    json.dump(data, f, indent=2)