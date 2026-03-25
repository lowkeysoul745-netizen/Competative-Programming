n = int(input())
lst = list(map(int,input().split()))
m = int(input())
min = lst[0]
for i in lst:
    if i<=min:
        min = i
res = m/min
print(round(m/min,2))
print(res)