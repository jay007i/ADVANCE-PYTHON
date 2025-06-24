def total_cost(items={}, currency='USD'):
    print(items)
    print(currency) #default values
    total = sum(items.values())
    print(f"total cost is: {total} {currency}")
cart = {"apple":1.00 , "banana":0.75, "orange":1.25}
total_cost(cart,'INR')    