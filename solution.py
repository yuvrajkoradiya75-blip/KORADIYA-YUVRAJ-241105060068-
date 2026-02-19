print("Stationery Store")

items = ["Pen", "Book", "Eraser"]
price = [10, 50, 5]

item = input("Enter item: ")
qty = int(input("Enter qty: "))

# Check if item exists
if item in items:
    index = items.index(item)
    total = price[index] * qty

    # Apply discount
    if total > 200:
        discount = total * 0.05
    else:
        discount = 0

    final_total = total - discount

    print("Item:", item)
    print("Total:", total)
    print("Discount:", discount)
    print("Final Amount:", final_total)

    for i in range(3):
        print("Sold")

    print("End")
else:
    print("Item not available")
