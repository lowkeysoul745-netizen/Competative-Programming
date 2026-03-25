n = int(input())
times = list(map(int, input().split()))
for i in range(1, n):
    key = times[i]
    j = i - 1
    while j >= 0 and times[j] > key:
        times[j + 1] = times[j]
        j -= 1
        times[j + 1] = key
print(times[2])