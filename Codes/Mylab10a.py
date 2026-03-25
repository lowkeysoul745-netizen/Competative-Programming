n1 = int(input())
lst1 = list(map(str, input().split()))
n2 = int(input())
lst2 = list(map(str, input().split()))
flag = False
for i in range(n2):
    if lst2[i] in lst1:
        print("found")
    else:
        print("Not Found")