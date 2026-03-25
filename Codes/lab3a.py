while True:
    a,b = map(int, input("Enter total no of number pairs and modulus number(n m):").split())
    sum = 0
    for i in range(a):
        n,m = map(int, input("Enter number pairs(a b):").split())
        sum += n**m
    print(sum % b)