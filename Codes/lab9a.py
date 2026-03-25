n = int(input())
arr = list(map(int,input().split()))
k = int(input())

j = 0
for i in arr:
    if i != k:
        j+=1
    else:
        print(j)