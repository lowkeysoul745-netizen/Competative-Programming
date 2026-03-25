def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Added input line to define n and k
n, k = map(int, input().split())

# The math logic remains exactly as you wrote it
denominator = factorial(k) * factorial(n - k)
combination = factorial(n) // denominator

print(combination) 