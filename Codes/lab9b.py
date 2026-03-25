n = int(input())
arr = list(map(int,input().split()))
id, k = map(int, input().split())


for i in range(n):
    if arr[i] == id and i<=k:
        print("Valid Access")
        break
    elif arr[i] == id and i>k:
        print("Late Access")
        break
else:
        print("Not Found")