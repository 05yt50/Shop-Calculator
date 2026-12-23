print("Welcome to the shop calculator")
items = []
prices = []
item_count = int(input("How many items do you want to buy? "))

for x in range(item_count):
    print("Welcome")
    item = input(f"What is item {x + 1}? ")
    items.append(item)
    item_price = float(input(f"What is the price of {item}? "))
    prices.append(item_price)

show_total = input("Do you want to see the total price and items? yes/no: ")
if show_total.lower() == "yes":
    print(items)
    print(sum(prices))
else:
    print("Press Enter to exit")