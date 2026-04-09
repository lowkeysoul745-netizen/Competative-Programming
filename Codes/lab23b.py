n = int(input())
cart = []

for _ in range(n):
    name, price = input().split()
    cart.append((name, int(price)))

d = int(input())
discount = {}

for _ in range(d):
    name, percent = input().split()
    discount[name] = int(percent)

total = 0
for name, price in cart:
    if name in discount:
        price = price - (price * discount[name] // 100)
    print(name, price)
    total += price

print("Total Price =", total)


# Input: 
# 4
# apple 100
# banana 50
# milk 80
# bread 40
# 2
# apple 10
# milk 20


# output : 
# apple 90
# banana 50
# milk 64
# bread 40
# Total Price = 244