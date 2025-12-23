from models import Dish

orders = []

print("WELCOME TO JOLLOF-WARS RESTAURANT")

while True:
    name = input("Enter dish name (or type 'done' to finish): ")

    if name == "done":
        break

    price = int(input("Enter price (GHS): "))
    spice = input("Enter spice level (Mild / Medium / Hot): ")

    dish = Dish(name, price, spice)
    orders.append(dish)

    print("Order added")
    
print("DAILY RECEIPT")

total = 0

for item in orders:
    print(item.name, "-", "GHS", item.price, "-", item.spice_level)
    total = total + item.price

print("--")
print("TOTAL REVENUE: GHS", total)
