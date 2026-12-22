
GST_RATE = 0.17


def calculate_price_with_tax(price, quantity):
    subtotal = price * quantity
    total_price = subtotal + subtotal * GST_RATE
    return total_price


# Safety-net tests
print(calculate_price_with_tax(100, 2))
print(calculate_price_with_tax(0, 5))
print(calculate_price_with_tax(50, 1))

assert calculate_price_with_tax(100, 2) == 234.0
assert calculate_price_with_tax(0, 5) == 0.0
assert calculate_price_with_tax(50, 1) == 58.5

print("Safety-net tests passed")
