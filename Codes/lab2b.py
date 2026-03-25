while True:
    a,m,p = map(int, input("Enter integers (a, m, p):").split())
    print(a**m % p)