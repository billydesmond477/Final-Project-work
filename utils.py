def calculate_total(orders):
    total = 0
    for item in orders:
        total = total + item.price
    return total
