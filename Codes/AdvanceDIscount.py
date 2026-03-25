n = int(input("Enter total no of items: "))

if n <= 100:
    total = 0
    for i in range(n):
        a, b = map(int, input("Enter price and discount separated by space: ").split())
        total += a * (1 - b / 100)

    # Apply additional discounts
    if 500 <= total < 1000:
        total -= total * 0.1
    elif total >= 1000:
        discount = total * 0.1
        if discount < 150:
            total -= 150
        else:
            total -= discount

    print("Total amount after discounts:", total)
else:
    print("Number of items should not exceed 100")