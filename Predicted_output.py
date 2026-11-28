def add_item(item, cart=[]):
    cart.append(item)
    return cart

cart_a = add_item("apple")
cart_b = add_item("banana", ["tangerine"])
cart_c = add_item("cherry", ["pomegranate", "eggplants"])
cart_d = add_item("watermelon")

print(cart_a)
print(cart_b)
print(cart_c)
print(cart_d)
print(cart_a is cart_d)

def predicted_output():
    return [
        ["apple", "banana"],
        ["apple", "banana"],
        ["cherry"],
        True
    ]

