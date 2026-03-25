while True:
    a, b, p, k = map(int, input("Enter integers (a b p k):").split())
    n = (a*b)%p
    rem = n % k
    if rem == 0:
        print("Divisible.")
    else:
        print("Not Divisible")