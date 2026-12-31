def price_and_discount(price):
    return price, price * 0.2

price, discount = price_and_discount(100)
print(price, discount)
def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("everything is fine")