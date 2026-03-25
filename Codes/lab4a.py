def fact(n):
    fact_result = 1
    for i in range(1, n+1):
        fact_result = fact_result * i
    return fact_result
    
while True:
    n , k = map(int, input("Enter total no of employees and size of each group (n k):").split())

    if k > n:
        print("Group size should not exceed ", n)
        continue
    else:
        result = fact(n)/(fact(k)*fact(n-k))
        print("Total no of combinations is ", int(result))